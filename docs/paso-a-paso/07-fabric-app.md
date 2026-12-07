# Fase 7 · Fabric App: consola de alertas

La consola permite a la analista de fraude revisar las alertas abiertas y decidir: fraude confirmado, falso positivo o escalada al gestor. La decisión se guarda en la SQL database de la app y vuelve al Lakehouse.

## Antes de empezar

La app lee dos tablas del Lakehouse que crea el notebook `01_cargar_lakehouse`: `app_alertas` y `app_movimientos`. Si en la fase 1 cargaste los CSV a mano, ejecuta ahora ese notebook.

Hoy la app trabaja con las alertas del histórico (las 53 abiertas). Las alertas que se calculan en tiempo real en el Eventhouse no aparecen en ella: el conector de Fabric Apps para KQL no está disponible para nuevos proyectos en esta versión.

## Pasos

1. Despliega la app con la CLI de Rayfin: [app/README.md](../../app/README.md).
2. En el Lakehouse, crea un **acceso directo** a la tabla `RevisionAlertas` de la SQL database de la app e importa `notebooks/02_sincronizar_revisiones.ipynb`.
3. Registra unas decisiones en la consola, ejecuta el notebook 02 y actualiza el grafo de la ontología: el agente ya las ve.

## Lo hecho hasta ahora (3, 4 y 7 de diciembre)

| Paso | Estado |
| --- | --- |
| Node.js v24 y `npm install` (690 paquetes) | ✅ |
| `rayfin/.env` con los dos identificadores | ✅ (a la tercera; ver abajo) |
| `npx rayfin login` | ✅ |
| Ensayo con `rayfin up --dry-run` | ✅ |
| `rayfin up` | ✅ `runtime`, `data`, `connectors` y `staticHosting` en *success* |
| Abrir la consola desde el área de trabajo | ✅ Lee las 53 alertas abiertas del Lakehouse |
| Registrar decisiones en la consola | ✅ Tres: `AL-00906` (fraude confirmado, con bloqueo), `AL-00912` (falso positivo) y `AL-00928` (escalada al gestor) |
| Acceso directo a `RevisionAlertas` en el Lakehouse | ✅ Una fila, la decisión sobre `AL-00906` |
| Notebook 02: copiar las decisiones a `revisiones` | ✅ 3 revisiones copiadas (7 de diciembre, tras un error de límite de Spark) |
| Recargar el grafo de la ontología | ✅ Dos veces: la del 4 de diciembre (**Succeeded**, visto en **Monitor**) y la del 7, completada a las 18:22 |
| Preguntar al agente por las decisiones | ✅ Responde con el cliente, la oficina y el bloqueo (P7), y encuentra la tarjeta con fraude confirmado que sigue activa (P8) |

### La consola, en marcha

En el área de trabajo `Bretema`, el despliegue deja varios elementos con el mismo nombre, «Consola de alertas», y es fácil abrir el que no es. El panel de navegación de Fabric (**Workspaces**, con el área de trabajo desplegada) enseña cómo se organizan:

![El panel de navegación del área de trabajo Bretema: la app Consola de alertas con sus tres elementos hijos](../../assets/capturas/88-app-elementos-en-el-area-de-trabajo.png)

- **Consola de alertas**, el elemento de arriba, del que cuelgan los demás: es la app. **Este es el que hay que abrir.**
- **Consola de alertas** con el icono de SQL: la base de datos de la app.
- **Consola de alertas** con el icono de casa: el punto de conexión SQL de análisis de esa base de datos. Si al abrirlo ves un explorador con *Schemas* y el botón **New SQL query**, estás aquí.
- **`Consola_de_alertas_gql`**: la API de GraphQL de la app.

En la misma captura se ve lo que cuelga de la ontología: el Eventhouse y su base de datos KQL, y el grafo. Sus identificadores están tapados.

La app se abre dentro del portal de Fabric, con la sesión que ya está iniciada. Arriba a la derecha tiene los botones **Open**, **Refresh**, **Manage app** y **Share**.

![La consola de alertas dentro de Fabric: 53 alertas pendientes, 14 de prioridad alta, el detalle de una ráfaga de operaciones y los últimos movimientos de la tarjeta](../../assets/capturas/87-app-consola-de-alertas.png)

Lo que se ve, leído del Lakehouse a través del conector `bretema`:

- **Indicadores:** 53 alertas pendientes, 14 de prioridad alta (puntuación de 80 o más), 0 decididas hoy y 20.559,89 € en operaciones bajo revisión. Coinciden con los CSV: 53 abiertas, repartidas en 14 altas, 14 medias y 25 bajas.
- **La cola**, ordenada por puntuación. La primera es `AL-00906`, una ráfaga de operaciones con 97 puntos.
- **El detalle** de la alerta elegida: el motivo, el cliente con su oficina y su gestora, la tarjeta (solo los cuatro últimos dígitos) y la operación, comparada con el gasto medio del cliente.
- **Los últimos movimientos de la tarjeta**, con las tres compras de la ráfaga marcadas como de riesgo alto.

En la captura se ha tapado el correo de la sesión, que la consola muestra en la cabecera.

Los otros elementos con ese nombre son la **SQL database** de la app y su punto de conexión SQL. La base de datos tiene la tabla `dbo.RevisionAlertas`, donde se guardarán las decisiones, y dos tablas internas (`dbo.Users` y `storage.objects`). Fabric avisa de que es un elemento hijo de la app y de que no hay que cambiar su esquema desde el portal.

![La SQL database de la app, con la tabla RevisionAlertas y el aviso de que es un elemento hijo de una Fabric App](../../assets/capturas/86-app-base-de-datos.png)

### La primera decisión

El 4 de diciembre se registró la primera decisión, sobre la alerta más urgente de la cola: `AL-00906`, una ráfaga de tres compras online en 23 minutos.

El formulario está al final del detalle de la alerta, debajo de los movimientos de la tarjeta. Tiene tres opciones (**Fraude confirmado**, **Falso positivo** y **Escalada al gestor**), una casilla para pedir el bloqueo de la tarjeta y un comentario opcional:

![El formulario de decisión relleno: fraude confirmado, bloqueo de la tarjeta y un comentario](../../assets/capturas/89-app-decision-formulario.png)

Al pulsar **Registrar decisión**, la consola confirma arriba a la derecha («Decisión registrada · AL-00906: fraude confirmado, con bloqueo de tarjeta»), quita la alerta de la cola y pasa a la siguiente. Los indicadores cambian en el momento: 52 pendientes, 13 de prioridad alta, 1 decidida hoy y 20.386,98 € en revisión, que son los 20.559,89 € de antes menos los 172,91 € de la operación decidida.

![La consola después de registrar la decisión: 52 pendientes, 1 decidida hoy y la siguiente alerta de la cola](../../assets/capturas/92-app-decision-registrada.png)

La siguiente alerta, `AL-00898`, aparece con el formulario en blanco, lista para decidir:

![La siguiente alerta de la cola, con el formulario de decisión vacío](../../assets/capturas/91-app-siguiente-alerta.png)

La pestaña **Decididas en la consola** lista lo decidido: cuándo, qué alerta, el cliente, la decisión, el comentario y quién la tomó. La app guarda el usuario de la sesión como analista; en la captura, el correo está tapado.

![La pestaña Decididas en la consola con la decisión sobre AL-00906](../../assets/capturas/93-app-decididas-en-la-consola.png)

Esa fila es un registro de la tabla `dbo.RevisionAlertas` de la SQL database de la app. La consola no cambia nada en el Lakehouse: lee de él las alertas y guarda las decisiones en su propia base de datos.

**Un tropiezo.** El primer intento de guardar falló con *Network error: Load failed*:

![El formulario con el aviso Network error: Load failed](../../assets/capturas/90-app-decision-error-de-red.png)

La capacidad se había reanudado unos minutos antes. La consola ya leía las alertas, pero la primera escritura no llegó a completarse. Cuatro minutos después, el mismo formulario se guardó sin problema, y la decisión quedó registrada una sola vez. Antes de una demo conviene reanudar la capacidad con margen y abrir la consola un rato antes.

### Las decisiones, de vuelta al Lakehouse

Las decisiones viven en la SQL database de la app. Para que el agente pueda responder sobre ellas tienen que llegar a la tabla `revisiones` del Lakehouse, que es la que está enlazada a la entidad **Revision** de la ontología. El primer paso es un **acceso directo**: el Lakehouse ve la tabla de la app sin copiarla.

Con Fabric en inglés:

1. Abre `Bretema_LH` en la vista **Lakehouse** (no en **SQL analytics endpoint**).
2. En **Explorer**, despliega **Tables**. En los tres puntos (**…**) del esquema **dbo**, elige **New table shortcut**.
3. En **New shortcut**, dentro de **Internal sources**, elige **Microsoft OneLake**.
4. Elige **Consola de alertas**, el elemento de tipo **SQL database**, y pulsa **Next**.
5. Despliega **Tables › dbo**, marca solo **RevisionAlertas**, pulsa **Next** y después **Create**.

El acceso directo aparece en **Tables › dbo** con un icono de enlace, entre `oficinas` y `revisiones`. Al abrirlo, la vista previa muestra lo que la consola ha guardado:

![El acceso directo RevisionAlertas en el Lakehouse: una fila con la decisión sobre AL-00906, fraude confirmado](../../assets/capturas/94-app-acceso-directo-revisionalertas.png)

- **Una fila**, la decisión del 4 de diciembre: `AL-00906`, `bloquear_tarjeta` a `true`, el comentario y `Fraude confirmado`.
- **`revisada_en`** está en hora UTC: `19:24:26`, que son las 20:24 de la península.
- **`id`** es el identificador que la app da a cada decisión; **`analista_email`** y **`analista_id`** identifican a quien decidió. En la captura, esos dos valores están tapados.

No hubo que esperar: la fila ya estaba disponible veinte minutos después de guardarla en la consola.

El siguiente paso es el notebook `02_sincronizar_revisiones`, que copia esta tabla a `revisiones`. Para tenerlo en Fabric:

1. En el área de trabajo `Bretema`, **Import › Notebook › From this computer › Upload**, y elige `notebooks/02_sincronizar_revisiones.ipynb` del repositorio.
2. Abre el notebook. Recién importado no tiene ningún origen de datos: en **Explorer** pone *No data sources added*.
3. Pulsa **Add data items** y elige **From OneLake catalog**. Marca `Bretema_LH` y añádelo. No uses **New lakehouse**, que crearía un Lakehouse vacío.

![El notebook 02 recién importado, con el menú Add data items desplegado: From OneLake catalog, From Real-Time hub y New lakehouse](../../assets/capturas/95-notebook-02-conectar-lakehouse.png)

4. Con `Bretema_LH` en el explorador, pulsa **Run all**.

Al terminar, la celda que copia los datos dice cuántas decisiones ha traído, y la siguiente las muestra cruzadas con la tabla `alertas`, para ver el tipo de cada una:

![El resultado del notebook 02: 1 revisiones copiadas a revisiones, y la tabla con la decisión sobre AL-00906, una ráfaga de operaciones con fraude confirmado](../../assets/capturas/96-notebook-02-revisiones-copiadas.png)

En la captura están tapados el nombre de quien ejecutó la celda y el correo de la analista.

**Un tropiezo: el Lakehouse por defecto.** En la primera ejecución, la celda que copia los datos falló con este mensaje, y Fabric canceló la siguiente:

```text
UnsupportedOperationException
No default context found, please attach a lakehouse before running spark sql queries with partial namespaces.
```

El Lakehouse estaba añadido al notebook, pero no como predeterminado, y el código usa nombres de tabla cortos (`RevisionAlertas`, `revisiones`). En esta versión de los notebooks, el menú de los tres puntos del Lakehouse solo ofrece **Refresh** y **Remove**: no hay opción para marcarlo como predeterminado. La solución es una celda de configuración, la primera del notebook:

```text
%%configure -f
{
    "defaultLakehouse": {
        "name": "Bretema_LH"
    }
}
```

`%%configure` tiene que ser lo primero de la celda. El notebook del repositorio ya la lleva.

### El agente ve la decisión

Con la decisión ya en `revisiones`, quedan dos pasos: recargar el grafo de la ontología y preguntar al agente.

**Recargar el grafo.** En el área de trabajo, abre el elemento `Ontology_Bretema_graph_…` y lanza la recarga desde el desplegable **Load data**. Mientras dura, arriba aparece *Data load is in progress*, con un botón **Cancel** que no hay que pulsar:

![El grafo de la ontología con el aviso Data load is in progress](../../assets/capturas/97-grafo-recarga-en-curso.png)

**Preguntar al agente.** En `AG_Bretema`, la pregunta del guion:

> ¿Qué decisiones se han registrado hoy en la consola de alertas? Dime el cliente, su oficina y si se pidió bloquear la tarjeta.

La respuesta, correcta: una decisión, **fraude confirmado**, de **Javier Rivas Carreira**, oficina **Vigo Centro (OF-18)**, con el bloqueo de tarjeta pedido. Coincide con los datos: la alerta `AL-00906` es de ese cliente y de esa oficina.

![El agente responde: hoy se ha registrado 1 decisión; Javier Rivas Carreira, oficina Vigo Centro, fraude confirmado, con bloqueo de tarjeta](../../assets/capturas/100-agente-decision-de-la-consola.png)

Para responder, el agente junta tres cosas: la decisión, que viene de la consola; el cliente de la alerta; y la oficina del cliente. Es el recorrido Revision → Alerta → Cliente → Oficina de la ontología. La analista solo eligió una opción y marcó una casilla.

**Un tropiezo: preguntar demasiado pronto.** La primera vez, a las 21:12, la misma pregunta dio una respuesta equivocada: que no había ninguna decisión registrada hoy.

![La primera respuesta del agente: no hay ninguna decisión registrada hoy](../../assets/capturas/98-agente-sin-decisiones-todavia.png)

Habían pasado nueve minutos desde el notebook 02 y la recarga del grafo seguía en curso. Tres minutos después, a otra pregunta («¿Cuántas revisiones hay registradas en total?»), el agente ya listó la decisión:

![El agente lista la única revisión registrada: alerta AL-00906, fraude confirmado](../../assets/capturas/99-agente-total-de-revisiones.png)

Y a las 21:17, la pregunta original, sin cambiar una palabra, dio la respuesta buena. Los datos tardan unos minutos en estar disponibles para el agente después del notebook. No comprobamos qué parte del retraso se debe a la recarga del grafo y cuál al punto de conexión SQL del Lakehouse, por el que el agente dijo estar consultando («Analyzing Bretema_LH LakehouseTables database»).

Dos detalles más de estas respuestas:

- La fecha de la decisión sale como `12/4/2026 7:24:26 PM`: formato de Estados Unidos y hora UTC. Son las 20:24 del 4 de diciembre en la península.
- En la demo conviene dejar unos cinco minutos entre el notebook 02 y la pregunta. El guion aprovecha ese rato para explicar la arquitectura.

### Dos decisiones más (7 de diciembre)

Para que la pregunta P7 del guion tenga sus tres respuestas, se registraron las otras dos decisiones: `AL-00912`, falso positivo, y `AL-00928`, escalada al gestor.

![La pestaña Decididas en la consola con tres decisiones: AL-00928 escalada al gestor, AL-00912 falso positivo y AL-00906 fraude confirmado con bloqueo de tarjeta](../../assets/capturas/106-consola-tres-decisiones.png)

Los indicadores cuadran con la cuenta hecha a mano: 50 pendientes (eran 52), 2 decididas hoy y 19.307,95 € en revisión, que son los 20.386,98 € de antes menos 45,00 € y 1.034,03 €. La prioridad alta baja de 13 a 12 porque `AL-00928` era una de ellas.

**Cuidado: cambiar el filtro no cambia la alerta abierta.** Pasó dos veces. Con el filtro **Media** recién pulsado, el detalle de la derecha seguía mostrando la última alerta seleccionada, `AL-00898` (prioridad alta, 96 puntos), con **Falso positivo** ya marcado. Un clic más en **Registrar decisión** habría guardado la decisión en la alerta equivocada. La secuencia segura:

1. Clic en la tarjeta de la alerta, en la lista de la izquierda.
2. Leer el identificador en la cabecera del detalle.
3. Solo entonces, decidir y **Registrar decisión**.

Es una mejora pendiente de la app: que al cambiar de filtro se abra la primera alerta de la lista o se vacíe el detalle.

### El notebook no arranca: límite de Spark en una F2

Con las tres decisiones en la consola, el notebook 02 falló en la primera celda:

![La celda %%configure del notebook 02 con el error InvalidHttpRequest, TooManyRequestsForCapacity, HTTP Response code 430](../../assets/capturas/107-notebook-limite-de-spark.png)

```text
[TooManyRequestsForCapacity] HTTP Response code 430: This Spark job can't be run because
you've hit spark overall capacity compute limit. To proceed, cancel an active Spark job
through the Monitoring hub, choose a larger capacity SKU, or try again later.
```

El mensaje dice que la capacidad no tiene sitio para otra sesión de Spark. En una F2 el cupo es pequeño y se llena con muy poco. Lo que se hizo, en orden:

1. **Mirar qué estaba en marcha.** El mensaje manda al **Monitoring hub**. En la barra izquierda de Fabric, **Monitor** no se ve a primera vista: está detrás de los tres puntos **…**. No había nada en **In progress**:

   ![La lista de actividades de Monitor: notebooks y recargas del grafo en Stopped, Succeeded o Failed; ninguna en curso](../../assets/capturas/108-monitor-sin-actividad.png)

2. **Reintentar.** Dos **Run all** seguidos dieron el mismo error.
3. **Parar y empezar limpio.** Se dejó de pulsar, se **pausó y se reanudó la capacidad** en Azure para cerrar cualquier sesión que quedara abierta, y se ejecutó **Run all** una sola vez.

Funcionó a la primera: la sesión estuvo lista en 5 segundos (a las 18:12:39) y a las 18:13, diez minutos después del primer error, el notebook había terminado:

![La última celda del notebook 02: 3 revisiones copiadas a revisiones, con AL-00928, AL-00912 y AL-00906 y su decisión](../../assets/capturas/109-notebook-tres-revisiones.png)

**Qué sabemos y qué no.** Lo que lo resolvió fue **pausar y reanudar la capacidad**. Lo que no sabemos es qué estaba ocupando Spark: **Monitor** no enseñaba ninguna sesión en curso. La sospecha es la primera celda, `%%configure -f`, que reinicia la sesión: si la anterior no ha terminado de cerrarse, hay dos a la vez, y cada **Run all** impaciente añade otra.

Lo que queda como norma en una F2:

- **Run all una sola vez**, y esperar. Arrancar la sesión tarda uno o dos minutos.
- Al terminar, **cerrar la sesión** con el cuadrado rojo que hay junto a **Standard session**, para devolver el Spark a la capacidad.
- Si sale el 430: mirar **Monitor** y cancelar lo que esté **In progress**. Si no hay nada, pausar y reanudar la capacidad: es lo que funcionó aquí.

De paso, esa lista de **Monitor** cerró una duda del día 4: la recarga del grafo de aquella noche (`Ontology_Bretema_graph_…`, a las 21:08) aparece como **Succeeded**.

### El agente ve las tres decisiones (7 de diciembre)

**Recargar el grafo.** En el elemento `Ontology_Bretema_graph_…`, el desplegable **Load data** de la barra. Nueve minutos después del notebook, el aviso de arriba decía *Data load completed at 07/12/2026, 18:22:01* y, debajo, *The graph is successfully backed by the ontology. Data load complete*:

![El grafo de la ontología con el aviso Data load completed, 9 nodos y 12 aristas](../../assets/capturas/110-grafo-recarga-completada.png)

**P7 · Lo que se ha decidido hoy.** La misma pregunta, hecha dos veces seguidas:

![El agente responde primero que no hay decisiones registradas hoy y, a la misma pregunta repetida, que hay dos: Carmen Quiroga Area, Vigo Bouzas, falso positivo; y Alba Silva Pazos, Vilagarcía de Arousa, escalada al gestor](../../assets/capturas/111-agente-decisiones-de-hoy.png)

- **Primera respuesta:** «No hay decisiones registradas hoy en la consola de alertas». Incorrecta.
- **Segunda respuesta, sin cambiar una palabra:** dos decisiones. Carmen Quiroga Area, oficina Vigo Bouzas (OF-19), falso positivo, sin bloqueo; y Alba Silva Pazos, oficina Vilagarcía de Arousa (OF-21), escalada al gestor, sin bloqueo. **Correcta**, en 18 segundos.

Son dos y no tres porque la pregunta dice «hoy» y la decisión sobre `AL-00906` es del día 4. En una demo real las tres se registran el mismo día.

Es lo mismo que pasó el 4 de diciembre: recién llegados los datos, el agente contesta primero que no hay nada y poco después contesta bien. Entonces fueron cinco minutos de diferencia; esta vez, un momento. La regla para la demo: **si dice que no hay decisiones, repetir la pregunta**.

**P8 · Lo que falta por hacer.**

![El agente responde que sí: una tarjeta terminada en 9588, estado Activa, alerta AL-00906](../../assets/capturas/112-agente-tarjeta-sigue-activa.png)

**Correcta**, en 17 segundos: la tarjeta terminada en 9588, de la alerta `AL-00906`, sigue **Activa** aunque la analista pidió bloquearla. Es justo el caso que describe la regla «Bloqueo tras fraude confirmado». El agente da el identificador interno de la revisión (tapado en la captura) en lugar del nombre del cliente; si hace falta, se le pregunta de quién es la tarjeta.

Con esto el ciclo queda probado de punta a punta con tres decisiones: consola, SQL database de la app, acceso directo, notebook, tabla `revisiones`, grafo y agente.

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

Ya con la app desplegada, al guardar la primera decisión salió uno más: *Network error: Load failed*, con la capacidad recién reanudada. Se resolvió esperando unos minutos y repitiendo.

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
