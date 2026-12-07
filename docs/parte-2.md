# Parte 2 (próximamente) · La ontología sobre datos en tiempo real

> **Estado: sin empezar.** Esta página dice qué se va a montar y qué queremos averiguar. Nada de lo que hay aquí está probado en Fabric todavía. La Parte 2 tendrá **su propio repositorio**, y esta página enlazará a él cuando se publique.

La **Parte 1** es todo lo que hay hoy en este repositorio: el Lakehouse, el Eventhouse, el simulador, el panel en tiempo real, Activator, la ontología, el agente de datos y la consola de alertas. En ella, la ontología `Ontology_Bretema` está enlazada **solo al Lakehouse**.

La **Parte 2** continúa la misma demo, con el mismo banco y los mismos datos, y añade una pieza: **enlazar la ontología también al Eventhouse**, para que el agente vea las operaciones que están llegando ahora.

## Por qué hace falta

En la Parte 1 hay dos mundos que no se tocan:

| | Qué sabe | Con qué se pregunta |
| --- | --- | --- |
| **El histórico** (Lakehouse) | Seis meses de operaciones, las alertas y las decisiones de la analista | El agente de datos, en lenguaje natural, a través de la ontología |
| **El directo** (Eventhouse) | Lo que envía el simulador cada segundo: las ráfagas de ahora mismo | KQL, el panel en tiempo real y Activator |

El agente encuentra la Gasolineira Ponte Alta recorriendo alerta → tarjeta → transacción → comercio, pero no ve la ráfaga que acaba de anunciar el simulador. Y `fn_rafagas` ve esa ráfaga al momento, pero hay que saber KQL para preguntarle.

La pregunta que hoy nadie puede hacerle al agente es esta:

> ¿Cuántas operaciones ha hecho en la última hora la tarjeta de la última ráfaga y en qué comercios?

La Parte 2 va de poder hacerla.

## Qué se va a montar

Una segunda ontología, `Ontology_Bretema_RT`, con el mismo vocabulario ([`ontologia/banco_bretema.ttl`](../ontologia/banco_bretema.ttl)). Solo cambia dónde se enlazan dos entidades:

| | Parte 1 · `Ontology_Bretema` | Parte 2 · `Ontology_Bretema_RT` |
| --- | --- | --- |
| Transaccion y Alerta | Tablas Delta `transacciones` y `alertas` del Lakehouse `Bretema_LH` | Tablas `transacciones` y `alertas` del Eventhouse `Bretema_EH` |
| Las otras siete entidades | Lakehouse | Lakehouse |
| Qué se gana | Las nueve entidades entran en el grafo y el agente recorre de la alerta al comercio | La ontología ve las operaciones del simulador según llegan |
| Qué se pierde | El tiempo real: el Lakehouse solo tiene el histórico | Por comprobar: según la documentación, lo enlazado al Eventhouse queda fuera del grafo |
| Estado | ✅ Montada y probada | ⏳ Parte 2 |

Y encima, un agente de datos que use esa ontología, para comparar sus respuestas con las de `AG_Bretema`.

## Lo que dice la documentación

Dos cosas de Microsoft Learn animan a intentarlo. Las dos están por comprobar con nuestros datos:

- **El Eventhouse es un origen admitido.** La [guía de enlace de datos de la ontología](https://learn.microsoft.com/fabric/iq/ontology/how-to-bind-data?wt.mc_id=studentamb_637257) lo lista entre las fuentes que se pueden enlazar, junto con el Lakehouse, la base de datos KQL, el Warehouse y otras.
- **El agente de la ontología elige el motor según el origen.** Según la [guía del agente de la ontología](https://learn.microsoft.com/fabric/iq/ontology/how-to-use-ontology-agent?wt.mc_id=studentamb_637257), usa KQL para las entidades enlazadas a un Eventhouse, SQL para las enlazadas a un Lakehouse y GQL para recorrer relaciones cuando la ontología tiene grafo.

El [tutorial oficial de la ontología](https://learn.microsoft.com/fabric/iq/ontology/tutorial-0-introduction?wt.mc_id=studentamb_637257) hace justo esa mezcla: datos estáticos en un Lakehouse y datos en directo en un Eventhouse.

## Lo que queremos averiguar

Son las preguntas que la documentación no deja claras y que solo se responden montándolo:

1. **¿Entran en el grafo las entidades enlazadas al Eventhouse?** La documentación decía que no cuando se preparó la guía. Si es así, ¿qué preguntas del guion dejan de funcionar?
2. **¿Hay que activar *OneLake availability* en las tablas del Eventhouse?** Viene desactivado. Si hace falta, ¿incluye los datos que ya estaban cargados o solo los nuevos?
3. **¿Pide el enlace una columna de tiempo?** Y, si la pide, ¿cómo cambia lo que el agente considera «lo último»?
4. **¿Cuánto tarda el agente en ver una operación recién llegada?** En la Parte 1 tardó varios minutos en ver una decisión nueva de la consola.
5. **¿Qué le cuesta a una capacidad F2?** Una ontología que consulta el Eventhouse puede mantenerlo siempre encendido, como pasa con Activator.
6. **¿Conviene una sola ontología con las dos fuentes, o dos?** Es la duda de diseño de fondo.

## De dónde se parte

Todo lo necesario ya está hecho en la Parte 1:

- El Eventhouse `Bretema_EH` con sus tablas y funciones ([fase 2](paso-a-paso/02-eventhouse.md)).
- El simulador enviando al Eventstream, con reintento si pierde la conexión ([fase 3](paso-a-paso/03-eventstream-simulador.md)).
- La ontología de la Parte 1, con sus doce relaciones y la tabla de mapeo de cada una ([`ontologia/README.md`](../ontologia/README.md)). Lo aprendido allí (las relaciones «no aptas», **Use mapping table**) vale igual para la segunda.
- El agente `AG_Bretema` y sus instrucciones, para reutilizarlas.

## Cómo se contará

En un **repositorio aparte**, que se enlazará desde aquí y desde la portada cuando esté publicado. Y con el mismo método que la Parte 1: paso a paso, con las capturas de cada pantalla, los errores que aparezcan y cómo se resuelven, en su propia guía y su propia bitácora.

Este repositorio se queda como está: la Parte 1 completa, que es el punto de partida de la segunda.

## Para saber más

Documentación oficial en Microsoft Learn:

- [¿Qué es Fabric IQ?](https://learn.microsoft.com/fabric/iq/overview?wt.mc_id=studentamb_637257)
- [¿Qué es la ontología (preview)?](https://learn.microsoft.com/fabric/iq/ontology/overview?wt.mc_id=studentamb_637257)
- [Tutorial de la ontología: introducción y preparación del entorno](https://learn.microsoft.com/fabric/iq/ontology/tutorial-0-introduction?wt.mc_id=studentamb_637257)
- [Enlazar datos en la ontología](https://learn.microsoft.com/fabric/iq/ontology/how-to-bind-data?wt.mc_id=studentamb_637257)
- [Usar el agente de la ontología](https://learn.microsoft.com/fabric/iq/ontology/how-to-use-ontology-agent?wt.mc_id=studentamb_637257)
- [Activar *OneLake availability* en un Eventhouse](https://learn.microsoft.com/fabric/real-time-intelligence/event-house-onelake-availability?wt.mc_id=studentamb_637257)
- [¿Qué es el grafo en Microsoft Fabric?](https://learn.microsoft.com/fabric/graph/overview?wt.mc_id=studentamb_637257)
- [Módulo de formación: crear una ontología con Fabric IQ](https://learn.microsoft.com/training/modules/create-ontology-with-fabric-iq/?wt.mc_id=studentamb_637257)
