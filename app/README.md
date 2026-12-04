# Consola de alertas · Fabric App

Aplicación web de Banco Brétema para el equipo de prevención del fraude. Se despliega como elemento **Fabric App (preview)** en el área de trabajo y se construye con la CLI y el SDK de [Rayfin](https://github.com/microsoft/rayfin): TypeScript, React y Vite.

![La consola de alertas desplegada en Fabric](../assets/capturas/87-app-consola-de-alertas.png)

- **Lee** las alertas abiertas y los movimientos de cada tarjeta del Lakehouse `Bretema_LH`, a través de su punto de conexión SQL de análisis (conector `bretema`, solo lectura).
- **Escribe** la decisión de la analista (Fraude confirmado, Falso positivo o Escalada al gestor) en la entidad `RevisionAlerta`, que Rayfin guarda en la SQL database propia de la app (tabla `RevisionAlertas`).
- Exige **inicio de sesión con Microsoft Entra ID**. Cualquier usuario autenticado lee todas las decisiones, pero solo puede crear decisiones a su nombre, y nadie puede editarlas ni borrarlas.

## Estructura

```text
app/
├── rayfin/
│   ├── rayfin.yml                     # Servicios: auth, datos, hosting y el conector bretema
│   ├── .env.example                   # Plantilla con los dos identificadores del Lakehouse
│   └── connectors/bretema/            # Entidades del Lakehouse: AppAlertas, AppMovimientos
├── packages/
│   ├── data/src/RevisionAlerta.ts     # La entidad que escribe la app, con sus permisos
│   ├── shared/src/index.ts            # Tipos compartidos con el navegador
│   └── frontend/src/
│       ├── App.tsx                    # Distribución de la consola
│       ├── hooks/use-consola.ts       # Alertas abiertas + decisiones, y registrar()
│       ├── hooks/use-detalle.ts       # Movimientos de la tarjeta e historial del cliente
│       └── components/                # Cabecera, indicadores, cola, detalle, formulario…
├── AGENTS.md y .agents/               # Instrucciones para agentes de código (plantilla de Microsoft)
└── package.json
```

## Desplegarla

Necesitas Node.js LTS (v20, v22 o v24), el tenant con **Fabric Apps (preview)** activado y el Lakehouse ya cargado con el notebook 01.

1. **Instala las dependencias** desde esta carpeta:

   ```bash
   cd app
   npm install
   ```

2. **Apunta la app a tu Lakehouse.** Copia la plantilla y rellena los dos identificadores:

   ```bash
   cp rayfin/.env.example rayfin/.env
   ```

   - `BRETEMA_WORKSPACE_ID`: el identificador del área de trabajo.
   - `BRETEMA_LAKEHOUSE_ID`: **el identificador del punto de conexión SQL de análisis** del Lakehouse, no el del Lakehouse. El nombre de la variable confunde; se mantiene para no romper despliegues ya hechos.

   Los dos salen de la dirección del navegador. Abre `Bretema_LH`, cambia arriba a la derecha a la vista **SQL analytics endpoint** y copia las dos partes:

   ```text
   https://app.fabric.microsoft.com/groups/<área de trabajo>/sqlanalyticsendpoints/<punto de conexión SQL>
   ```

   Hazlo antes que nada: mientras falten esos dos valores, cualquier comando de `rayfin` (incluso `--help`) se detiene con un aviso de variable no definida.

   Detalles que ahorran tiempo:

   - **No uses el identificador del Lakehouse** (el de la dirección `/lakehouses/…`). Es el que devuelve `npx rayfin connector search`, pero con él el despliegue termina con el conector en *warning* y el error `Source attachment failed`.
   - VS Code no encuentra `rayfin/.env` con Cmd+P porque Git lo ignora. Ábrelo desde el panel de archivos o rellénalo desde la terminal:

     ```bash
     printf 'BRETEMA_WORKSPACE_ID=<área de trabajo>\nBRETEMA_LAKEHOUSE_ID=<punto de conexión SQL>\n' > rayfin/.env
     cat rayfin/.env
     ```

   - Para comprobar que llegas al Lakehouse y que están las tablas `app_alertas` y `app_movimientos`, después de `npx rayfin login`:

     ```bash
     npx rayfin connector inspect --workspace "Bretema" --item "Bretema_LH" --type fabric-sqlanalytics
     ```

     Usa esta forma, con nombres. `npx rayfin connector inspect --name bretema` falla con un 400 porque no sustituye las variables de `rayfin.yml`.

3. **Compila el paquete de datos, inicia sesión y despliega** en tu área de trabajo:

   ```bash
   npx tsc -b packages/data --force
   npx rayfin login
   npx rayfin up --workspace "Bretema" --item-name "Consola de alertas"
   npx rayfin up status
   ```

   La primera línea genera `packages/data/dist/index.js`. Sin ella, `rayfin up` se para con `Package exports entry not found`. Lleva `--force` porque, si queda una caché de compilación de un intento anterior, `tsc -b` a secas no genera nada.

   `rayfin up` crea el elemento Fabric App y su SQL database, aplica el esquema de `RevisionAlerta`, configura el conector y publica la web. Para ver antes qué va a hacer, usa `npx rayfin up --dry-run`. El despliegue ha ido bien cuando el resumen dice:

   ```text
   Component results:
     runtime: success
     data: success
     connectors: success
     staticHosting: success
   ```

   Si has tenido que repetirlo y pregunta si usa el elemento «Consola de alertas» que ya existe, responde que sí.

   `rayfin up` reescribe `rayfin/rayfin.yml` (quita los comentarios y añade la dirección de la app) y `rayfin/.env`. No subas esos cambios locales al repositorio.

4. **Ábrela** desde el área de trabajo `Bretema`: la app se ejecuta dentro del portal de Fabric (`embedded.only: true` en `rayfin.yml`) y usa la sesión que ya tienes abierta. El despliegue crea varios elementos llamados «Consola de alertas»: la consola es el de arriba, del que cuelgan los demás (su SQL database, el punto de conexión SQL de esta y la API `Consola_de_alertas_gql`), que no hay que tocar. Está explicado con captura en la [guía de la fase 7](../docs/paso-a-paso/07-fabric-app.md#la-consola-en-marcha).

5. **Compártela** con quien vaya a usarla: necesita el permiso **Ejecutar e interactuar** sobre la app. Consulta [Compartir una Fabric App](https://learn.microsoft.com/fabric/apps/share-app?wt.mc_id=studentamb_637257).

## Conector y permisos

El conector `bretema` lee con la identidad de la app (`auth.type: application` en `rayfin.yml`), que en las Fabric Apps actuales es la de quien es propietario del elemento, es decir, quien la despliega. Esa persona necesita acceso de lectura al Lakehouse; quien usa la consola no lo necesita.

Las entidades `AppAlertas` y `AppMovimientos` están escritas a mano a partir del esquema que crea el notebook 01, siguiendo el contrato del paquete `@microsoft/rayfin-connector-fabric-graphql`. Si cambias las tablas `app_alertas` o `app_movimientos`, actualiza esas dos clases. Para comprobar el acceso al Lakehouse después del primer despliegue:

```bash
npx rayfin connector inspect --workspace "Bretema" --item "Bretema_LH" --type fabric-sqlanalytics --entity app_alertas --rows 1
```

## Desarrollo

```bash
npm run typecheck   # tipos de los tres paquetes
npm run lint
npm test
npx rayfin up       # los conectores no funcionan con `rayfin dev`, solo desplegados
```

`npm run dev` levanta la web en local con el backend de Fabric, pero el conector del Lakehouse solo responde en la app desplegada. Para cambios de diseño, despliega con `npx rayfin up staticapp deploy`, que solo vuelve a publicar la web.

Si trabajas con un agente de código (GitHub Copilot, Claude Code…), `AGENTS.md` y `.agents/skills/` le explican la plantilla y le dicen dónde leer la documentación de Rayfin de la versión instalada.

## Problemas frecuentes

| Síntoma | Qué revisar |
| --- | --- |
| `rayfin up` falla por `BRETEMA_WORKSPACE_ID` | Falta `rayfin/.env` o algún identificador está vacío. `cat rayfin/.env` tiene que mostrar los dos valores detrás del `=`. |
| `404 Not Found … this Fabric capacity … is currently not available` o `CapacityNotActive` | La capacidad está pausada o arrancando. Reanúdala en Azure, espera a que esté **Active** y repite el comando. |
| `Package exports entry not found: …/packages/data/dist/index.js` | Falta compilar el paquete de datos: `npx tsc -b packages/data --force`. |
| Conector en *warning*: `Source attachment failed` | `BRETEMA_LAKEHOUSE_ID` lleva el identificador del Lakehouse. Tiene que ser el del punto de conexión SQL de análisis (dirección `/sqlanalyticsendpoints/…`). Corrígelo en `rayfin/.env` y repite `rayfin up`. |
| `connector inspect --name bretema` da `400 … missing or invalid information` | Ese comando no sustituye las variables de `rayfin.yml`. Usa `--workspace "Bretema" --item "Bretema_LH" --type fabric-sqlanalytics`. |
| `403 Forbidden … requires your Fabric Apps to run embedded in the Fabric portal` | El inquilino solo admite apps dentro del portal. `rayfin.yml` tiene que llevar `staticHosting.embedded.only: true` y `assetAccess: protected` (así viene en este repositorio). |
| 401 o 403 al desplegar | Vuelve a ejecutar `npx rayfin login` y repite `npx rayfin up`. |
| Al registrar una decisión sale `Network error: Load failed` | Visto con la capacidad recién reanudada: la consola ya leía, pero la escritura no llegó. Pulsa **Actualizar**, comprueba en **Decididas en la consola** que no se guardó y repite pasados unos minutos. |
| La consola dice que no puede cargar los datos | Quien desplegó la app no tiene acceso de lectura al Lakehouse, o el notebook 01 no ha creado `app_alertas`. |
| La app no aparece como tipo de elemento | El ajuste **Fabric Apps (preview)** no está activo o tu región no lo admite. |
| Página en blanco tras desplegar | Revisa la consola del navegador; suele ser una entidad del conector que no coincide con la tabla. |
