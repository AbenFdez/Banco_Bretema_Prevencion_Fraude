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
| `rayfin/.env` con los dos identificadores | ✅ |
| `npx rayfin login` | ✅ |
| Comprobar el Lakehouse con `rayfin connector search` | ✅ `Bretema_LH`, tipo Lakehouse, con permiso para conectarlo |
| Ensayo con `rayfin up --dry-run` | ✅ |
| `rayfin up` | En curso: dos errores, el segundo con solución |

Los dos errores del primer despliegue:

1. **`404 Not Found`: la capacidad «is currently not available».** Salió en el primer intento y no en el segundo, sin tocar nada. La capacidad F2 estaba en uso.
2. **`403 Forbidden`: «Your tenant administrator requires your Fabric Apps to run embedded in the Fabric portal».** El inquilino solo admite apps que se abren dentro del portal de Fabric. Solución: `staticHosting.embedded.only: true` en `app/rayfin/rayfin.yml`, con `assetAccess: protected`. El repositorio ya lo trae así.

Además, en el primer despliegue Rayfin reescribe `rayfin/.env` con otro formato y guarda una copia en `rayfin/.env.bak`. Git ignora los dos archivos.

## Qué apuntar en la bitácora

- Salida de `npx rayfin up` y la URL de la app.
- Captura de la consola con una alerta abierta.
- Cuánto tarda una decisión en llegar al agente: notebook 02 más el refresco del grafo.

## Para saber más

Documentación oficial en Microsoft Learn:

- [¿Qué es Fabric Apps?](https://learn.microsoft.com/fabric/apps/overview?wt.mc_id=studentamb_637257)
- [Crear tu primer proyecto de Fabric Apps](https://learn.microsoft.com/fabric/apps/create-app?wt.mc_id=studentamb_637257)
- [Compartir una Fabric App](https://learn.microsoft.com/fabric/apps/share-app?wt.mc_id=studentamb_637257)
