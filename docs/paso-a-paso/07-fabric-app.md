# Fase 7 · Fabric App: consola de alertas

La consola permite a la analista de fraude revisar las alertas abiertas y decidir: fraude confirmado, falso positivo o escalada al gestor. La decisión se guarda en la SQL database de la app y vuelve al Lakehouse.

## Antes de empezar

La app lee dos tablas del Lakehouse que crea el notebook `01_cargar_lakehouse`: `app_alertas` y `app_movimientos`. Si en la fase 1 cargaste los CSV a mano, ejecuta ahora ese notebook.

Hoy la app trabaja con las alertas del histórico (las 53 abiertas). Las alertas que se calculan en tiempo real en el Eventhouse no aparecen en ella: el conector de Fabric Apps para KQL no está disponible para nuevos proyectos en esta versión.

## Pasos

1. Despliega la app con la CLI de Rayfin: [app/README.md](../../app/README.md).
2. En el Lakehouse, crea un **acceso directo** a la tabla `RevisionAlertas` de la SQL database de la app e importa `notebooks/02_sincronizar_revisiones.ipynb`.
3. Registra unas decisiones en la consola, ejecuta el notebook 02 y actualiza el grafo de la ontología: el agente ya las ve.

## Lo hecho hasta ahora (3 de diciembre)

| Paso | Estado |
| --- | --- |
| Node.js v24 y `npm install` (690 paquetes) | ✅ |
| `rayfin/.env` con los dos identificadores | ✅ (a la tercera; ver abajo) |
| `npx rayfin login` | ✅ |
| Ensayo con `rayfin up --dry-run` | ✅ |
| `rayfin up` | ✅ `runtime`, `data`, `connectors` y `staticHosting` en *success* |
| Abrir la consola desde el área de trabajo | ✅ Lee las 53 alertas abiertas del Lakehouse |
| Registrar una decisión en la consola | Pendiente |
| Acceso directo a `RevisionAlertas` y notebook 02 | Pendiente |

### La consola, en marcha

En el área de trabajo `Bretema`, el despliegue deja varios elementos con el mismo nombre, «Consola de alertas». La consola es el de tipo **App**; se abre dentro del portal de Fabric, con la sesión que ya está iniciada.

![La consola de alertas dentro de Fabric: 53 alertas pendientes, 14 de prioridad alta, el detalle de una ráfaga de operaciones y los últimos movimientos de la tarjeta](../../assets/capturas/87-app-consola-de-alertas.png)

Lo que se ve, leído del Lakehouse a través del conector `bretema`:

- **Indicadores:** 53 alertas pendientes, 14 de prioridad alta (puntuación de 80 o más), 0 decididas hoy y 20.559,89 € en operaciones bajo revisión. Coinciden con los CSV: 53 abiertas, repartidas en 14 altas, 14 medias y 25 bajas.
- **La cola**, ordenada por puntuación. La primera es `AL-00906`, una ráfaga de operaciones con 97 puntos.
- **El detalle** de la alerta elegida: el motivo, el cliente con su oficina y su gestora, la tarjeta (solo los cuatro últimos dígitos) y la operación, comparada con el gasto medio del cliente.
- **Los últimos movimientos de la tarjeta**, con las tres compras de la ráfaga marcadas como de riesgo alto.

En la captura se ha tapado el correo de la sesión, que la consola muestra en la cabecera.

Los otros elementos con ese nombre son la **SQL database** de la app y su punto de conexión SQL. La base de datos tiene la tabla `dbo.RevisionAlertas`, donde se guardarán las decisiones, y dos tablas internas (`dbo.Users` y `storage.objects`). Fabric avisa de que es un elemento hijo de la app y de que no hay que cambiar su esquema desde el portal.

![La SQL database de la app, con la tabla RevisionAlertas y el aviso de que es un elemento hijo de una Fabric App](../../assets/capturas/86-app-base-de-datos.png)

### Los errores del despliegue

El despliegue necesitó siete intentos. Estos son los errores, en el orden en que salieron, y lo que los resolvió:

| # | Error | Causa | Solución |
| --- | --- | --- | --- |
| 1 | `Environment variable 'BRETEMA_WORKSPACE_ID' … is not defined` | `rayfin/.env` existía, pero con las dos líneas vacías | Rellenarlo y comprobarlo con `cat rayfin/.env` |
| 2 | `404 Not Found`: la capacidad «is currently not available» | La capacidad no estaba lista en ese momento | Repetir el comando |
| 3 | `403 Forbidden`: «requires your Fabric Apps to run embedded in the Fabric portal» | El inquilino solo admite apps dentro del portal | `staticHosting.embedded.only: true` en `rayfin.yml` (ya está así en el repositorio) |
| 4 | `Package exports entry not found: …/packages/data/dist/index.js` | El paquete de datos no estaba compilado, y `tsc -b` no generaba nada por una caché anterior | `npx tsc -b packages/data --force` |
| 5 | Conector en *warning*: `Source attachment failed` | El conector llevaba el identificador del Lakehouse | Poner el del **punto de conexión SQL de análisis** |
| 6 | `CapacityNotActive` | La capacidad se había pausado a mitad de las pruebas | Reanudarla en Azure |

El quinto es el que más costó. `npx rayfin connector search` devuelve el Lakehouse con su propio identificador, y lo lógico es usarlo. Pero el conector `fabric-sqlanalytics` necesita el identificador del punto de conexión SQL de análisis, que es otro elemento con el mismo nombre. Se ve en la dirección del navegador al abrir el Lakehouse en la vista **SQL analytics endpoint**: `…/sqlanalyticsendpoints/<identificador>`. Lo confirmó el README de otra Fabric App publicada en GitHub ([ms-exam-study-tracker](https://github.com/ShbWatson/ms-exam-study-tracker)), que describe el mismo error.

Otros dos detalles:

- `npx rayfin connector inspect --name bretema` falla siempre con un 400, porque no sustituye las variables de `rayfin.yml`. Para comprobar el Lakehouse hay que usar `--workspace "Bretema" --item "Bretema_LH" --type fabric-sqlanalytics`, que lista las tablas.
- `rayfin up` reescribe `rayfin/rayfin.yml` y `rayfin/.env` en local (y guarda una copia en `rayfin/.env.bak`). Git ignora los `.env`; los cambios de `rayfin.yml` no se suben.

Los pasos, ya corregidos, están en [app/README.md](../../app/README.md).

## Qué apuntar en la bitácora

- Salida de `npx rayfin up` y la URL de la app.
- Captura de la consola con una alerta abierta.
- Cuánto tarda una decisión en llegar al agente: notebook 02 más el refresco del grafo.

## Para saber más

Documentación oficial en Microsoft Learn:

- [¿Qué es Fabric Apps?](https://learn.microsoft.com/fabric/apps/overview?wt.mc_id=studentamb_637257)
- [Crear tu primer proyecto de Fabric Apps](https://learn.microsoft.com/fabric/apps/create-app?wt.mc_id=studentamb_637257)
- [Compartir una Fabric App](https://learn.microsoft.com/fabric/apps/share-app?wt.mc_id=studentamb_637257)
