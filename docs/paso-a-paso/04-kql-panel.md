# Fase 4 · KQL y panel en directo

Con el simulador enviando, KQL permite ver el fraude a medida que ocurre. Las funciones de detección se crearon en la fase 2 (`kql/02_funciones.kql`).

## 1. Conjunto de consultas

1. **Nuevo elemento › Conjunto de consultas KQL** (**+ New item › KQL Queryset**), con el nombre `KQL_Fraude`, conectado a la base de datos `Bretema_EH`. Todavía sin crear: el 6 de diciembre las consultas se ejecutaron en `Bretema_EH_queryset`, el conjunto que Fabric crea junto a la base de datos, y sirve igual.
2. Pega [`kql/03_consultas_demo.kql`](../../kql/03_consultas_demo.kql). Cada bloque se ejecuta por separado.

Orden recomendado para la demo:

| Paso | Consulta | Qué se ve |
| --- | --- | --- |
| 1 | A2 | El histórico (161.462 operaciones de junio a noviembre) y el tiempo real creciendo |
| 2 | B1 | Operaciones por minuto y canal, con `render timechart` |
| 3 | B2 | Mapa de Galicia con las operaciones presenciales |
| 4 | B5 | Las ráfagas de la última hora, con tarjeta, cliente y oficina |
| 5 | B6 | Todas esas tarjetas pasaron por la Gasolineira Ponte Alta |
| 6 | C2 | El histórico ya lo decía: 23 de 27 tarjetas con fraude pasaron por Ponte Alta |
| 7 | C4 | Y había 3 tarjetas con fraude que el motor nunca alertó |

**B6, comprobada el 6 de diciembre.** A los diez minutos de arrancar el simulador había cuatro ráfagas, y las cuatro tarjetas habían pasado por la gasolinera entre el 4 y el 9 de octubre:

![La consulta B6 en el Eventhouse: cuatro ráfagas con cliente, oficina, tarjeta, operaciones, importe total y paso_por_ponte_alta = true](../../assets/capturas/52-eventhouse-rafagas-ponte-alta.png)

La primera fila es la ráfaga que el simulador anunció a las `18:34:17` UTC: 3 compras y 1.926,53 €, lo mismo que decía el aviso.

Los operadores que conviene explicar: `lookup` (cruce con las tablas de referencia), `row_window_session` (agrupa operaciones de una tarjeta separadas por menos de 15 minutos), `make-series` con `series_decompose_anomalies` (anomalías en la serie diaria) y `render`.

## 2. Real-Time Dashboard «Fraude en directo»

> **Estado a 6 de diciembre de 2026:** panel creado y guardado con **cinco mosaicos**, con datos del simulador. Se queda así; los otros cuatro de la lista son opcionales. Los nombres de los botones son los de Fabric en inglés, tal como estaban ese día.

### Crear el panel y conectarlo a los datos

1. En el workspace `Bretema`: **+ New item** › **Real-Time Dashboard**. Nombre: `Fraude en directo`. **Create**.
2. El panel se abre vacío y pide un origen de datos. En **Add data source**, bajo **Suggested from the Workspace**, elige **`Bretema_EH`**.

   ![El panel recién creado con el menú Add data source abierto: Eventhouse, Azure Data Explorer, Azure Monitor y, sugeridos del área de trabajo, Bretema_EH y el Eventhouse de la ontología](../../assets/capturas/53-panel-origen-de-datos.png)

   En la lista aparece también `Ontology_Bretema_eh_…`. Es el Eventhouse vacío que Fabric creó solo con la ontología (fase 6): no es ese.

3. `Bretema_EH` queda en el panel **Data sources**, a la derecha, con el número de mosaicos que lo usan.

### Un mosaico, paso a paso

1. **Add visual** y el tipo de visual: **Stat** para un número, **Area chart** para un gráfico de áreas, **Table** para una tabla.
2. Se abre el editor del mosaico. A la izquierda, las pestañas **Data** y **Visual setup**; abajo, el **Query editor**; arriba, la vista previa. Pega la consulta y pulsa **Run**.

   ![El editor de un mosaico: la consulta en el Query editor, el resultado 1.995 en la vista previa y los botones Apply y Discard](../../assets/capturas/54-panel-primer-mosaico.png)

3. En **Visual setup**, cambia el título (*Untitled*) por el del mosaico.
4. **Apply**. El mosaico aparece en el panel.
5. Guarda con el icono del disquete, arriba a la izquierda.

En las consultas, `_startTime` y `_endTime` son los extremos del selector **Time range** del panel, que por defecto está en **Last 1 hour**. No hay que definirlos: el panel los trae.

Los mosaicos nacen pequeños y con el título cortado. Se agrandan arrastrando su esquina inferior derecha y se mueven arrastrándolos:

![Los tres indicadores recién creados: Operaciones 2.465, Importe 274.293,57 y Alertas de prioridad alta 50, con los títulos cortados](../../assets/capturas/55-panel-tres-indicadores.png)

### Los cinco mosaicos hechos

Las consultas están en [`kql/04_panel_tiempo_real.kql`](../../kql/04_panel_tiempo_real.kql), con el mismo número.

| Nº | Título en el panel | Visual | Valor el 6 de diciembre, a los 20 minutos de simulador |
| --- | --- | --- | --- |
| 1 | Operaciones | Stat | 2.637 |
| 2 | Importe Aprobado | Stat | 290.849,43 € |
| 3 | Alerta de prioridad alta | Stat | 52 |
| 4 | Operaciones por minuto y canal | Area chart | Unas 120 por minuto entre Cajero, Online y Presencial |
| 8 | Ráfagas Detectadas | Table | 9 filas |

![El panel Fraude en directo: tres indicadores, el gráfico de operaciones por minuto y canal, y la tabla de ráfagas detectadas con nueve filas](../../assets/capturas/56-panel-fraude-en-directo.png)

### Lo que cuenta la tabla de ráfagas

La tabla tiene nueve filas y dos clases de ráfaga:

- **Siete con `paso_por_ponte_alta = Sí`.** Empiezan a las 18:34, 18:37, 18:40, 18:43, 18:46, 18:49 y 18:52 UTC: una cada tres minutos, que es la cadencia del simulador. Entre 3 y 5 compras y de 1.900 € a 2.600 € cada una. Son las ráfagas de fraude.
- **Dos con `No`**, las dos de la oficina de Lalín: Lorena Sobrino Lema, 3 compras por 291,22 €, y Clínica Dental Fraga, S.L.P., 3 compras por 101,24 €. No pueden ser ráfagas del simulador, que solo las lanza sobre tarjetas que pasaron por Ponte Alta. Son clientes del tráfico normal que hicieron tres compras online seguidas.

Esto no es un fallo: es la historia de la demo, en directo. La regla «tres compras online seguidas» salta igual con un fraude de 2.000 € que con tres compras pequeñas de un cliente normal. Lo que las separa es el contexto: el importe y haber pasado por la gasolinera. Con unas 25 compras online por minuto (se ve en el gráfico) repartidas entre 3.199 tarjetas, es esperable que en veinte minutos un par de clientes coincidan por azar.

En el gráfico, el último punto siempre cae: es el minuto en curso, todavía incompleto. En esta captura hay algo más: el simulador perdió la conexión entre las `18:53` y las `18:58` UTC, y por eso no aparece la ráfaga que tocaba a las 18:55. Está contado en la [fase 3](03-eventstream-simulador.md).

### El panel se queda en cinco mosaicos

Decisión del 6 de diciembre: **con estos cinco basta**. Cuentan lo que hay que contar (cuánto se mueve, cuántas alertas graves hay y qué ráfagas acaban de aparecer) y los cuatro que faltaban se construyen igual, sin enseñar nada nuevo de Fabric.

Quedan como **opcionales**, con sus consultas en [`kql/04_panel_tiempo_real.kql`](../../kql/04_panel_tiempo_real.kql): el mapa (5), las alertas por tipo (6), la cola de alertas (7) y los países de las compras online (9).

Antes de la demo conviene:

- Alinear los tres indicadores en una fila, encima del gráfico.
- Activar la actualización automática. Según la documentación está en **Manage** › **Refresh settings** › **Live refresh**; todavía sin probar aquí.

> En una F2, desactiva la actualización automática al terminar la demo.

## Comprobación

- [x] B5 y B6 muestran las ráfagas del simulador. El 6 de diciembre: la primera, comprobada contra su aviso (tarjeta, clienta, oficina, 3 compras, 1.926,53 €); las seis siguientes, por su cadencia de tres minutos.
- [ ] En el panel, el mosaico de alertas de prioridad alta sube cuando llega una ráfaga.
- [ ] El mapa muestra puntos en Galicia y, de vez en cuando, en Portugal.

## Qué apuntar en la bitácora

- Captura del panel con una ráfaga recién detectada.
- Consultas que hayan tardado más de unos segundos.

## Para saber más

Documentación oficial en Microsoft Learn:

- [Conjuntos de consultas KQL](https://learn.microsoft.com/fabric/real-time-intelligence/kusto-query-set?wt.mc_id=studentamb_637257)
- [Crear un Real-Time Dashboard](https://learn.microsoft.com/fabric/real-time-intelligence/dashboard-real-time-create?wt.mc_id=studentamb_637257)
- [Referencia rápida de KQL](https://learn.microsoft.com/kusto/query/kql-quick-reference?view=microsoft-fabric&wt.mc_id=studentamb_637257)

Siguiente: [Fase 5 · Alertas automáticas](05-activator.md)
