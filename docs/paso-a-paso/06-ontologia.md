# Fase 6 · Ontología y agente de datos

La ontología da nombre de negocio a lo que hay en el Lakehouse y en el Eventhouse. Se sigue el mismo patrón que el tutorial de Microsoft: **las entidades estáticas se enlazan al Lakehouse y las que llegan en tiempo real, al Eventhouse**.

| Entidad | Origen | Tabla | Clave |
| --- | --- | --- | --- |
| Oficina | Lakehouse `Bretema_LH` | `oficinas` | `oficina_id` |
| Gestor | Lakehouse | `gestores` | `gestor_id` |
| Cliente | Lakehouse | `clientes` | `cliente_id` |
| Cuenta | Lakehouse | `cuentas` | `cuenta_id` |
| Tarjeta | Lakehouse | `tarjetas` | `tarjeta_id` |
| Comercio | Lakehouse | `comercios` | `comercio_id` |
| Transaccion | **Eventhouse `Bretema_EH`** | `transacciones` (histórico y tiempo real) | `transaccion_id` |
| Alerta | **Eventhouse** | `alertas` | `alerta_id` |
| Revision | Lakehouse | `revisiones` (solo si haces la fase 7) | `revision_id` |

## Pasos

Los pasos detallados, con las relaciones, las reglas y las instrucciones del agente, están en [ontologia/README.md](../../ontologia/README.md). En resumen:

1. **New item › Ontology (preview)**, con el nombre `Ontology_Bretema`. Se abre vacía, con tres opciones en **Get started**.

   ![La ontología Ontology_Bretema recién creada, vacía, con las opciones Start with Ontology agent, Import ontology y Learn more](../../assets/capturas/60-ontologia-vacia.png)

2. **Import ontology** con `ontologia/banco_bretema.ttl`: crea 9 entidades y 12 relaciones con descripciones y sinónimos.

   ![El lienzo de la ontología tras la importación, con las entidades y sus relaciones](../../assets/capturas/61-ontologia-importada.png)

   Es el modelo, todavía sin datos: las propiedades y las filas llegan en el paso siguiente.

3. Enlaza cada entidad con su tabla según la tabla de arriba (**Bind data › OneLake catalog**). Para Transaccion y Alerta, abre el Eventhouse `Bretema_EH` en lugar del Lakehouse. Si el asistente pide una columna de marca de tiempo, elige `fecha_hora`.

   ![Pestaña Configure de la entidad Oficina después de enlazarla: siete propiedades, cada una con su columna de la tabla oficinas](../../assets/capturas/65-ontologia-entidad-oficina.png)

   Así queda una entidad enlazada. El recorrido pantalla a pantalla (elegir la tabla, revisar las propiedades y definir la clave) está en [ontologia/README.md](../../ontologia/README.md#3-enlazar-cada-entidad-con-su-tabla).

4. Elige la clave de cada entidad y configura las 12 relaciones.
5. Añade las cuatro reglas de negocio.
6. **Grafo**: materialízalo con las entidades del Lakehouse. Las del Eventhouse no entran en el grafo, que solo admite tablas Delta de Lakehouse o bases de datos reflejadas.
7. **Agente de datos** `AG_Bretema` con la ontología como fuente y las instrucciones del README de la ontología.

## Dos variantes, dos ontologías

La ontología admite las dos fuentes: tablas de Lakehouse y tablas de un Eventhouse. En la demo hacemos las dos variantes, cada una en su propio elemento Ontology, para enseñar qué se gana y qué se pierde con cada una. El archivo Turtle es el mismo; solo cambia dónde se enlazan Transaccion y Alerta.

| | Variante A · Todo en el Lakehouse | Variante B · Lakehouse y Eventhouse |
| --- | --- | --- |
| Elemento | `Ontology_Bretema` | `Ontology_Bretema_RT` |
| Transaccion y Alerta | Tablas Delta `transacciones` y `alertas` de `Bretema_LH` | Tablas `transacciones` y `alertas` de `Bretema_EH` |
| Resto de entidades | Lakehouse | Lakehouse |
| Qué ganas | Las nueve entidades entran en el grafo: el agente recorre alerta → tarjeta → transacción → comercio | La ontología ve las operaciones del simulador en cuanto llegan |
| Qué pierdes | El tiempo real: el Lakehouse solo tiene el histórico | Transaccion y Alerta quedan fuera del grafo |
| Preguntas del guion | P1 a P8 | P1, P5 y la pregunta sobre la última ráfaga |
| Requisito | Notebook `01_cargar_lakehouse`, que crea también `transacciones` y `alertas` en el Lakehouse | Fases 2 y 3 hechas |

La tabla del principio de esta página describe la variante B. Para la variante A, enlaza Transaccion y Alerta al Lakehouse igual que las demás.

Empieza por la variante A: es la que responde a las preguntas del punto de compromiso. Que las entidades del Eventhouse no entren en el grafo es lo que indicaba la documentación cuando se preparó la guía; anota en la bitácora lo que diga **Review validation** al materializarlo.

## Preguntas para probar el agente

| Pregunta | Respuesta esperada |
| --- | --- |
| ¿Cuántas alertas abiertas hay y qué oficinas tienen más? | 53; Vigo Centro 12, Vigo Bouzas 5, Ourense Centro 4 |
| De las tarjetas con fraude confirmado desde el 15 de octubre, ¿en qué comercio coincidieron más en los 60 días anteriores? | Gasolineira Ponte Alta, 23 de 27 |
| ¿Cuántas operaciones ha hecho en la última hora la tarjeta de la última ráfaga y en qué comercios? | La anunciada por el simulador (requiere Transaccion enlazada al Eventhouse) |

Más preguntas y respuestas en el [guion de la demo](../guion-demo.md).

## Qué apuntar en la bitácora

- El resumen de la importación del Turtle: cuántos elementos quedaron como *Preserved*, *Fixed automatically* o *Not supported*.
- Si el enlace con el Eventhouse pidió columna de tiempo y cómo se comportó.
- En la variante B, qué entidades marca el grafo como no aptas.
- Las respuestas reales del agente a cada pregunta.

Siguiente: [Fase 7 · Fabric App](07-fabric-app.md)
