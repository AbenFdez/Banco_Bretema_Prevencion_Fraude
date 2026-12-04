# Consola de alertas · Fabric App

Aplicación web de Banco Brétema para el equipo de prevención del fraude. Se despliega como elemento **Fabric App (preview)** en el área de trabajo y se construye con la CLI y el SDK de [Rayfin](https://github.com/microsoft/rayfin): TypeScript, React y Vite.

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

2. **Apunta la app a tu Lakehouse.** Copia la plantilla y rellena los dos identificadores, que ves en la URL del Lakehouse (`/groups/<área de trabajo>/lakehouses/<lakehouse>`):

   ```bash
   cp rayfin/.env.example rayfin/.env
   ```

   Hazlo antes que nada: mientras falten esos dos valores, cualquier comando de `rayfin` (incluso `--help`) se detiene con un aviso de variable no definida.

   Tres detalles que ahorran tiempo:

   - Abre el Lakehouse en la vista **Lakehouse**, no en la de **SQL analytics endpoint**: en esta última la dirección lleva `/sqlanalyticsendpoints/` y otro identificador, que no es el que hace falta.
   - VS Code no encuentra `rayfin/.env` con Cmd+P porque Git lo ignora. Ábrelo desde el panel de archivos o rellénalo desde la terminal:

     ```bash
     printf 'BRETEMA_WORKSPACE_ID=<área de trabajo>\nBRETEMA_LAKEHOUSE_ID=<lakehouse>\n' > rayfin/.env
     cat rayfin/.env
     ```

   - Para confirmar el identificador, después de `npx rayfin login`:

     ```bash
     npx rayfin connector search "Bretema" --workspace-id "$(grep BRETEMA_WORKSPACE_ID rayfin/.env | cut -d= -f2)" --type fabric-sqlanalytics --json
     ```

     Tiene que devolver `Bretema_LH` con `"itemType":"Lakehouse"` y el mismo `itemId` que has puesto.

3. **Inicia sesión y despliega** en tu área de trabajo:

   ```bash
   npx rayfin login
   npx rayfin up --workspace "Bretema" --item-name "Consola de alertas"
   npx rayfin up status
   ```

   `rayfin up` compila la app, crea el elemento Fabric App y su SQL database, aplica el esquema de `RevisionAlerta`, configura el conector y publica la web. Al terminar muestra la URL. Para ver antes qué va a hacer, usa `npx rayfin up --dry-run`.

4. **Ábrela** desde el área de trabajo `Bretema`: la app se ejecuta dentro del portal de Fabric (`embedded.only: true` en `rayfin.yml`) y usa la sesión que ya tienes abierta.

5. **Compártela** con quien vaya a usarla: necesita el permiso **Ejecutar e interactuar** sobre la app. Consulta [Compartir una Fabric App](https://learn.microsoft.com/fabric/apps/share-app?wt.mc_id=studentamb_637257).

## Conector y permisos

El conector `bretema` lee con la identidad de la app, que es la de quien la despliega (`auth.type: application` en `rayfin.yml`). Esa persona necesita acceso de lectura al Lakehouse; quien usa la consola no lo necesita.

Las entidades `AppAlertas` y `AppMovimientos` están escritas a mano a partir del esquema que crea el notebook 01, siguiendo el contrato del paquete `@microsoft/rayfin-connector-fabric-graphql`. Si cambias las tablas `app_alertas` o `app_movimientos`, actualiza esas dos clases. Para comprobar el acceso al Lakehouse después del primer despliegue:

```bash
npx rayfin connector inspect --name bretema --entity AppAlertas --rows 1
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
| `404 Not Found … this Fabric capacity … is currently not available` | Comprueba en Azure que la capacidad está activa y repite el comando. En la F2 de la demo falló una vez y al reintentar pasó. |
| `403 Forbidden … requires your Fabric Apps to run embedded in the Fabric portal` | El inquilino solo admite apps dentro del portal. `rayfin.yml` tiene que llevar `staticHosting.embedded.only: true` y `assetAccess: protected` (así viene en este repositorio). |
| 401 o 403 al desplegar | Vuelve a ejecutar `npx rayfin login` y repite `npx rayfin up`. |
| La consola dice que no puede cargar los datos | Quien desplegó la app no tiene acceso de lectura al Lakehouse, o el notebook 01 no ha creado `app_alertas`. |
| La app no aparece como tipo de elemento | El ajuste **Fabric Apps (preview)** no está activo o tu región no lo admite. |
| Página en blanco tras desplegar | Revisa la consola del navegador; suele ser una entidad del conector que no coincide con la tabla. |
