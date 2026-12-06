# Fase 3 · Simulador en directo con Eventstream

Un **Eventstream** recibe las operaciones que envía el simulador y las deja, segundo a segundo, en la tabla `transacciones` del Eventhouse. Cómo está hecho el simulador: [simulador/README.md](../../simulador/README.md).

```mermaid
flowchart LR
    SIM["simulador_transacciones.py<br/>(tu ordenador)"] -->|"Event Hubs (AMQP)"| EP[Endpoint personalizado]
    subgraph Bretema_ES
        EP --> DST[Destino Eventhouse]
    end
    DST --> T[("Bretema_EH<br/>transacciones")]
```

## 1. Crear el Eventstream

1. **New item › Eventstream**, con el nombre `Bretema_ES`.
2. En el lienzo, elige **Use custom endpoint** (o **Add source › Custom endpoint**) y pulsa **Add**. Puedes dejar el nombre que propone.

   ![El lienzo del Eventstream Bretema_ES en modo edición: el origen Custom endpoint unido al flujo Bretema_ES-stream](../../assets/capturas/40-eventstream-origen.png)

   Quedan dos cajas unidas: el **origen** (el punto de entrada al que enviará el simulador) y el **flujo** `Bretema_ES-stream`. Arriba dice **Edit mode**: nada funciona todavía hasta pulsar **Publish**.
3. **Añade el destino.** Pulsa el **+** que hay a la derecha de `Bretema_ES-stream` y elige **Eventhouse**. Creada desde ahí, la caja del destino nace conectada al flujo. En el panel de la derecha:
   - **Data ingestion mode:** **Direct ingestion**.
   - **Destination name:** `transacciones`
   - **Workspace:** `Bretema` · **Eventhouse:** `Bretema_EH` · **KQL Database:** `Bretema_EH`

   Si usas **Add destination** de la barra superior, la caja queda suelta: el panel avisa con *«This operation is missing an input to work»* y **Save** no se activa. Se arregla arrastrando una línea desde el punto de la derecha de `Bretema_ES-stream` hasta el punto rojo de la izquierda del destino.
4. Pulsa **Save** y después **Publish**.

   ![El Eventstream publicado, en modo Live: origen, flujo y destino transacciones unidos; el destino tiene un triángulo de aviso](../../assets/capturas/41-eventstream-publicado.png)

   Arriba a la derecha pasa de **Edit** a **Live**. El triángulo del destino indica que falta decirle a qué tabla van los eventos: se hace en el paso 4 de esta fase, cuando ya estén llegando, porque el asistente necesita verlos para proponer las columnas.

## 2. Copiar la cadena de conexión

El simulador se identifica ante el Eventstream con una **cadena de conexión**. Es una clave de acceso: no la pegues en el repositorio, en un chat ni en una captura.

1. Con el Eventstream en modo **Live**, haz clic en la caja del origen. Abajo se abre el panel **Details**. En **Protocol**, deja **Event Hub**, que es el protocolo que usa el simulador.

   ![El Eventstream con el origen seleccionado y el panel Details: protocolo Event Hub y, a la izquierda, Basic, Entra ID Authentication y SAS Key Authentication](../../assets/capturas/42-eventstream-detalles-del-origen.png)

2. A la izquierda del panel, elige **SAS Key Authentication**. Aparecen las claves, ocultas con puntos. La que hace falta es **Connection string-primary key**, no **Primary key**.

   ![El panel SAS Key Authentication con las claves ocultas y los iconos de copiar en gris](../../assets/capturas/43-eventstream-claves-del-origen.png)

3. **El icono de copiar de las filas ocultas está desactivado.** Para copiar hay que pulsar antes el **ojo** de la fila, que muestra el valor; entonces el icono se activa. Después de copiar, vuelve a pulsar el ojo para ocultarlo. Mientras el valor esté a la vista, nada de capturas.

### Pasarla al simulador sin que se vea (macOS)

Lo cómodo es que la terminal la recoja del portapapeles, sin pegarla a mano. Pero hay una trampa: si copias un comando para pegarlo en la terminal, el portapapeles deja de tener la clave. Por eso el comando va **primero** y espera él solo:

```bash
echo "Esperando la clave: ve a Fabric y pulsa copiar en Connection string-primary key…"; until [[ "$(pbpaste)" == Endpoint=sb://*EntityPath=* ]]; do sleep 1; done; export EVENTSTREAM_CONEXION="$(pbpaste)"; printf '' | pbcopy; echo "Clave recibida: ${#EVENTSTREAM_CONEXION} caracteres. Portapapeles vaciado."
```

1. Pégalo en la terminal y pulsa Intro. Se queda esperando.
2. Ve a Fabric y copia la cadena (ojo, copiar, ojo).
3. La terminal escribe sola `Clave recibida: … caracteres. Portapapeles vaciado.`

Solo acepta un texto que empiece por `Endpoint=sb://` y contenga `EntityPath=`, así que no puede guardar por error otra cosa, como el nombre del origen. La clave queda en la variable `EVENTSTREAM_CONEXION` de esa terminal, no aparece en pantalla ni en el historial, y el portapapeles se vacía. Para cancelar la espera, **Ctrl+C**.

El simulador hay que arrancarlo en **esa misma terminal**: otra terminal nueva no conoce la variable.

En Windows (PowerShell): `$env:EVENTSTREAM_CONEXION = Get-Clipboard`, después de copiar la cadena.

## 3. Arrancar el simulador

En tu ordenador, desde la carpeta del repositorio:

```bash
# Prueba en seco, sin enviar nada: un minuto de operaciones en pantalla
python simulador/simulador_transacciones.py --destino consola --duracion 1 --datos datos

# La librería de envío, si no la tienes
pip install azure-eventhub

# Envío al Eventstream durante 30 minutos, con la clave ya en EVENTSTREAM_CONEXION
python simulador/simulador_transacciones.py --destino eventstream --duracion 30 --datos datos
```

![El simulador en marcha: carga 3.199 tarjetas activas y 294 comercios, y anuncia ráfagas de fraude, compras en Portugal, importes inusuales y un intento con tarjeta bloqueada](../../assets/capturas/44-simulador-en-marcha.png)

Lo que se ve en esa ejecución, la del 4 de diciembre:

- Arranca con **3.199 tarjetas activas**, **294 comercios** y las **70 tarjetas activas que pasaron por Ponte Alta**, que son las candidatas a sufrir una ráfaga.
- Envía unas **120 operaciones por minuto**: 597 en los primeros cinco minutos.
- Anuncia cada escenario: dos ráfagas de fraude (las tarjetas `TJ-001250` y `TJ-003221`), compras en Portugal, importes inusuales y un intento con una tarjeta bloqueada.
- Las horas entre corchetes están en **UTC**: una menos que en la península en invierno.

Alternativa sin ordenador: importa `notebooks/03_simulador_tiempo_real.ipynb`, cambia su lenguaje a **Python**, pega la cadena de conexión en la celda de parámetros y ejecútalo. Consume capacidad mientras la sesión está abierta.

## 4. Comprobar que llega y configurar el destino

**En el Eventstream.** Haz clic en la caja del centro, `Bretema_ES-stream`, y abre **Data preview**. Tienen que aparecer las operaciones del simulador, con su identificador `TX-RT-…`:

![La vista previa del flujo Bretema_ES-stream con las operaciones que envía el simulador](../../assets/capturas/45-eventstream-eventos-llegando.png)

**El destino todavía no guarda nada.** Al seleccionar la caja `transacciones`, la vista previa dice *No data to preview… Node is not configured*. Es el triángulo rojo: el destino sabe a qué Eventhouse van los datos, pero no a qué tabla.

![El destino transacciones con el triángulo de aviso y el mensaje No data to preview: Node is not configured](../../assets/capturas/46-eventstream-destino-sin-configurar.png)

**Configurarlo**, con el simulador enviando, porque el asistente necesita ver eventos:

1. Con el destino seleccionado, abre **Details** y pulsa **Configure**. Se abre el asistente **Get data**, el mismo de la carga de CSV.
2. En **Configure**, elige la tabla **`transacciones`** que ya existe. No uses **New table**: lo nuevo tiene que caer junto al histórico.

   ![El asistente Get data: lista de tablas de Bretema_EH para elegir el destino](../../assets/capturas/47-eventstream-destino-elegir-tabla.png)

3. En **Inspect**, comprueba que el formato es **JSON** y que la muestra reparte los campos en las ocho columnas de la tabla, sin ninguna nueva con sufijo (`importe_eur_1`, por ejemplo). El asistente propone un mapeo nuevo, `transacciones_mapping`; en el desplegable se puede elegir uno existente.

   ![El paso Inspect: formato JSON, 50 eventos de muestra y las columnas transaccion_id, tarjeta_id, comercio_id, fecha_hora, importe_eur y canal](../../assets/capturas/48-eventstream-destino-inspeccionar.png)

4. **Finish** y, en el resumen, **Close**.

**En el Eventhouse.** En `Bretema_EH_queryset` (cuelga de la base de datos `Bretema_EH`, en el panel izquierdo):

```kusto
transacciones
| where transaccion_id startswith "TX-RT-"
| summarize operaciones = count(), primera = min(fecha_hora), ultima = max(fecha_hora),
            importes_vacios = countif(isnull(importe_eur)),
            retraso_segundos = datetime_diff('second', now(), max(fecha_hora))
```

![El resultado en el Eventhouse: 415 operaciones en tiempo real, ningún importe vacío y 1 segundo de retraso](../../assets/capturas/49-eventhouse-transacciones-en-directo.png)

El 4 de diciembre, a los cuatro minutos de configurar el destino:

| Columna | Valor | Qué dice |
| --- | --- | --- |
| `operaciones` | 415 | Unas 2 por segundo, lo que envía el simulador |
| `importes_vacios` | 0 | El importe entra en su columna, con su tipo |
| `retraso_segundos` | 1 | Del simulador a la tabla, un segundo |

Un detalle que conviene saber: la primera operación guardada es de las 22:03 (`21:03` UTC), y el simulador enviaba desde las 21:47. **Lo que llegó antes de configurar el destino no se guardó en la tabla.** En la demo, el destino tiene que estar configurado antes de arrancar.

Para ver más: la consulta A1 de [`kql/03_consultas_demo.kql`](../../kql/03_consultas_demo.kql).

## 5. Una ráfaga, vista en directo

Es la comprobación que cierra la fase: el simulador anuncia una ráfaga de fraude y la función `fn_rafagas` del Eventhouse la encuentra sola, sin que nadie le diga qué tarjeta buscar.

**En la terminal.** Con la capacidad reanudada y el destino ya configurado, captura la clave y arranca el simulador como en los pasos 2 y 3. A los veinte segundos anuncia la primera ráfaga. La función necesita tres compras de la misma tarjeta, y la tercera llega entre 24 y 75 segundos después del aviso: espera un minuto largo antes de consultar.

![La terminal: clave recibida, simulador en marcha y el aviso de una ráfaga de fraude con la tarjeta TJ-001250](../../assets/capturas/50-simulador-rafaga-anunciada.png)

**En el Eventhouse.** En `Bretema_EH_queryset`:

```kusto
fn_rafagas(15m)
```

![El resultado de fn_rafagas(15m): una fila con la tarjeta TJ-001250, de Rocío Vidal Otero, oficina Vigo Centro](../../assets/capturas/51-eventhouse-rafaga-detectada.png)

El 6 de diciembre:

| Dónde | Qué se ve |
| --- | --- |
| Simulador, `18:34:17` UTC | Anuncia 3 compras online por 1.926,53 € con la tarjeta `TJ-001250` (`**** 5062`), de Rocío Vidal Otero, oficina Vigo Centro |
| Eventhouse, `18:36` UTC | `fn_rafagas(15m)` devuelve **una fila**, con esa misma tarjeta, clienta (`CL-00915`) y oficina |
| Columnas `inicio` y `fin` | De `18:34:40` a `18:34:58`: 18 segundos, que la columna `minutos` redondea a 0,3 |

Dos cosas que explican los números:

- **La primera compra llega 23 segundos después del aviso.** El simulador anuncia la ráfaga entera en el momento de decidirla y después envía sus compras una a una, separadas entre 8 y 25 segundos. Por eso `inicio` es posterior a la hora del aviso.
- **La función no sabe nada del simulador.** Busca tarjetas con tres o más compras online seguidas en la ventana que se le pide (aquí, 15 minutos) y añade el nombre del cliente y de la oficina desde las tablas de referencia. Que devuelva justo la tarjeta anunciada es la prueba de que el camino entero funciona: simulador, Eventstream, tabla `transacciones` y función.

Las columnas `operaciones`, `importe_total`, `comercios`, `paises` y `estado_tarjeta` quedan a la derecha, fuera de la captura. La consulta B6 de la [fase 4](04-kql-panel.md) las enseña: **3 compras y 1.926,53 €**, lo mismo que anunció el simulador.

En la demo, este es el momento de enseñar el tiempo real: se deja el simulador en marcha, se espera al aviso en la terminal y se ejecuta `fn_rafagas(15m)` delante del público.

## Si el simulador pierde la conexión

Ha pasado dos veces, y las dos con el mismo mensaje:

```text
azure.eventhub.exceptions.ConnectError: Failed to initiate the connection due to exception:
[Errno 8] nodename nor servname provided, or not known
Error condition: ErrorCondition.SocketError
```

![El final del error en la terminal: ConnectError, Errno 8, nodename nor servname provided, or not known](../../assets/capturas/57-simulador-error-de-conexion.png)

El mensaje dice que el ordenador no ha conseguido averiguar la dirección del servidor del Eventstream.

| Día | Qué pasó |
| --- | --- |
| 4 de diciembre | El simulador se cortó a los 25 minutos de arrancar |
| 6 de diciembre | Se cortó a los 22 minutos, entre las `18:53` y las `18:58` UTC, **con la capacidad encendida**: el panel y las consultas funcionaban a la vez. Al relanzarlo, a las `19:10`, falló de nuevo al conectar. Cuatro minutos después, la comprobación de abajo conectaba con todo |

**Qué sabemos y qué no.** Es un fallo **intermitente** al resolver el nombre del servidor desde el ordenador: aparece, dura unos minutos y se va. No es la clave (un error de clave da otro mensaje) y no es la pausa de la capacidad, que fue la primera sospecha el día 4: el día 6 pasó con la capacidad encendida. La causa exacta no la hemos encontrado. Los dos cortes llegaron pasados veinte minutos de envío; con dos casos, no se puede decir si es casualidad.

**Cómo comprobarlo.** En la terminal que tiene la clave:

```bash
python scripts/comprobar_conexion_eventstream.py
```

No enseña la clave ni el nombre del servidor; solo dice si cada destino conecta:

![La comprobación en la terminal: la clave tiene 221 caracteres y conectan Internet, Fabric y el Eventstream por los puertos 5671 y 443](../../assets/capturas/58-simulador-diagnostico-conexion.png)

| Resultado | Qué significa |
| --- | --- |
| Fallan todas las líneas | No hay internet |
| Solo fallan las del Eventstream | Una VPN, un cortafuegos o la red de la oficina cortan el puerto 5671. Prueba con otra red |
| Todo conecta | El corte fue pasajero: vuelve a lanzar el simulador |

**El arreglo.** Hasta el 6 de diciembre el simulador se paraba al primer corte. Desde entonces **reintenta solo**: avisa, espera y vuelve a conectar durante cinco minutos, y al recuperar la conexión envía lo pendiente con su hora original. Los avisos tienen esta forma (las horas son un ejemplo):

```text
[18:56:02] Sin conexión con el Eventstream (ConnectError: …). Reintentando hasta 5 min; Ctrl+C para parar.
[18:56:40] Conexión recuperada tras 38 s. Sigue el envío.
```

El plazo se cambia con `--reintentar` (en minutos; `0` vuelve al comportamiento anterior). Un error de clave no se reintenta: falla al momento. El reintento está probado con cortes simulados y contra una dirección que no existe; **falta verlo actuar en un corte real**.

En la demo, mientras dura un corte no llegan operaciones nuevas al panel. Si pasa, se nota en el gráfico de operaciones por minuto, que cae a cero y se recupera.

## Al terminar

Para el simulador con **Ctrl+C** y, después, pausa la capacidad en Azure. No hay prueba de que hacerlo al revés rompa nada, pero un simulador enviando a una capacidad pausada no sirve y solo deja errores en la terminal.

## Qué apuntar en la bitácora

- La latencia real: el valor de `retraso_segundos` en A1.
- Si el asistente del destino creó un mapeo propio o usaste `transacciones_json`.
- Cualquier error del simulador al enviar, con su mensaje.
- La hora del aviso de una ráfaga y la fila que devuelve `fn_rafagas(15m)`.

## Para saber más

Documentación oficial en Microsoft Learn:

- [Introducción a Eventstream](https://learn.microsoft.com/fabric/real-time-intelligence/event-streams/overview?wt.mc_id=studentamb_637257)
- [Origen de aplicación personalizada en Eventstream](https://learn.microsoft.com/fabric/real-time-intelligence/event-streams/add-source-custom-app?wt.mc_id=studentamb_637257)
- [Enviar eventos con Python (`azure-eventhub`)](https://learn.microsoft.com/azure/event-hubs/event-hubs-python-get-started-send?wt.mc_id=studentamb_637257)

Siguiente: [Fase 4 · KQL y panel en directo](04-kql-panel.md)
