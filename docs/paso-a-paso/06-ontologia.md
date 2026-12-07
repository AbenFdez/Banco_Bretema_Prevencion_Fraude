# Fase 6 · Ontología y agente de datos

La ontología da nombre de negocio a los datos del banco. En esta **Parte 1** las nueve entidades se enlazan al **Lakehouse**, y así entran todas en el grafo que recorre el agente.

El tutorial de Microsoft sigue otro patrón: las entidades estáticas al Lakehouse y las que llegan en tiempo real, al Eventhouse. Esa ontología, con Transaccion y Alerta enlazadas al Eventhouse, es la **[Parte 2](../parte-2.md)** de la demo y todavía no está montada. La tabla enseña los dos orígenes:

| Entidad | Origen en la Parte 1 | Tabla | Clave |
| --- | --- | --- | --- |
| Oficina | Lakehouse `Bretema_LH` | `oficinas` | `oficina_id` |
| Gestor | Lakehouse | `gestores` | `gestor_id` |
| Cliente | Lakehouse | `clientes` | `cliente_id` |
| Cuenta | Lakehouse | `cuentas` | `cuenta_id` |
| Tarjeta | Lakehouse | `tarjetas` | `tarjeta_id` |
| Comercio | Lakehouse | `comercios` | `comercio_id` |
| Transaccion | Lakehouse. En la Parte 2: **Eventhouse `Bretema_EH`** | `transacciones` | `transaccion_id` |
| Alerta | Lakehouse. En la Parte 2: **Eventhouse** | `alertas` | `alerta_id` |
| Revision | Lakehouse | `revisiones` (solo si haces la fase 7) | `revision_id` |

## Lo hecho en Fabric, pantalla a pantalla

Estado a 3 de diciembre de 2026: ontología `Ontology_Bretema` creada, vocabulario importado, las nueve entidades enlazadas con el Lakehouse `Bretema_LH` y las doce relaciones configuradas. Es la variante A (todo en el Lakehouse). La explicación completa de cada pantalla está en [ontologia/README.md](../../ontologia/README.md).

| | Paso | Hecho |
| ---: | --- | :---: |
| 1 | Activar el ajuste del inquilino | ✅ |
| 2 | Crear la ontología | ✅ |
| 3 | Importar entidades y relaciones | ✅ |
| 4 | Enlazar las nueve entidades y definir sus claves | ✅ |
| 5 | Configurar las doce relaciones | ✅ |
| 6 | Generar el grafo | ✅ 9 nodos y 12 aristas |
| 7 | Crear el agente de datos y probarlo | ✅ Creado; dos preguntas probadas |

### 1. Activar el ajuste del inquilino

Engranaje › **Admin portal** › **Tenant settings** › buscar `ontology` › **Enabled**.

![El ajuste Users can create Ontology (preview) items, activado para toda la organización](../../assets/capturas/02-ajuste-ontologia-activado.png)

### 2. Crear la ontología

**New item › Ontology (preview)**, con el nombre `Ontology_Bretema`. Se abre vacía y ofrece tres caminos: un agente que guía la creación, importar un archivo o leer la documentación.

![La ontología recién creada, vacía, con las opciones de Get started](../../assets/capturas/60-ontologia-vacia.png)

### 3. Importar entidades y relaciones

**Import ontology** con `ontologia/banco_bretema.ttl`. Resultado: 9 tipos de entidad y 12 tipos de relación. Es el modelo, todavía sin datos.

![El lienzo de la ontología tras la importación: entidades y relaciones](../../assets/capturas/61-ontologia-importada.png)

### 4. Enlazar cada entidad con su tabla

Para cada entidad: **…** › **Bind data** › **OneLake catalog** › `Bretema_LH` › la tabla.

![Pantalla inicial de Bind data: elegir el origen en OneLake catalog](../../assets/capturas/62-ontologia-bind-data-inicio.png)

El catálogo enseña solo diez tablas; `transacciones` aparece al pulsar **Show more Tables**.

![El catálogo de OneLake con las tablas de Bretema_LH y el enlace Show more Tables](../../assets/capturas/67-ontologia-catalogo-tablas.png)

La tabla queda como origen principal (**Primary**) de la entidad.

![La tabla oficinas como origen principal de la entidad Oficina](../../assets/capturas/63-ontologia-origen-oficinas.png)

En **Properties**, Fabric propone una propiedad por columna, con su nombre y su tipo.

![Bind data: Properties, con las siete propiedades de Oficina y su columna de origen](../../assets/capturas/64-ontologia-propiedades-oficina.png)

Al pulsar **Create** se abre la ficha de la entidad: propiedades enlazadas, relaciones, descripción y sinónimos.

![Ficha de la entidad Oficina, pestaña Configure](../../assets/capturas/65-ontologia-entidad-oficina.png)

La pestaña **Instances** enseña las filas reales, leídas del Lakehouse.

![Pestaña Instances de Oficina: las oficinas de la tabla](../../assets/capturas/66-ontologia-instancias-oficina.png)

Por último, **Define entity type key**. Con la clave definida, aparece su nombre y un icono de llave.

![Ficha de Revision con la clave revision_id definida](../../assets/capturas/68-ontologia-revision-con-clave.png)

| Entidad | Tabla de `Bretema_LH` | Clave | Propiedades |
| --- | --- | --- | ---: |
| Oficina | `oficinas` | `oficina_id` | 7 |
| Gestor | `gestores` | `gestor_id` | 4 |
| Cliente | `clientes` | `cliente_id` | 11 |
| Cuenta | `cuentas` | `cuenta_id` | 6 |
| Tarjeta | `tarjetas` | `tarjeta_id` | 10 |
| Comercio | `comercios` | `comercio_id` | 9 |
| Transaccion | `transacciones` | `transaccion_id` | 8 |
| Alerta | `alertas` | `alerta_id` | 12 |
| Revision | `revisiones` (vacía hasta la fase 7) | `revision_id` | 7 |

### 5. Configurar las relaciones

Clic en la relación en el **Explorer**; el lienzo la resalta y aparece **View Relationship Type details**.

![La relación trabaja_en seleccionada en el explorador](../../assets/capturas/69-ontologia-relacion-seleccionada.png)

En su ficha se elige la misma propiedad en el origen y en el destino. La tabla con las doce está en [ontologia/README.md](../../ontologia/README.md#4-configurar-las-relaciones).

![Ficha de la relación trabaja_en: origen Gestor, destino Oficina y una propiedad por elegir en cada lado](../../assets/capturas/70-ontologia-relacion-trabaja-en.png)

Con las dos propiedades elegidas y guardada:

![La relación trabaja_en configurada: oficina_id en los dos lados](../../assets/capturas/71-ontologia-relacion-configurada.png)

Cada relación se configura en **su propia ficha**. No se cambian el origen ni el destino: vienen puestos de la importación.

![El lienzo con trabaja_en entre Gestor y Oficina y el resto de relaciones en su sitio](../../assets/capturas/72-ontologia-lienzo-relaciones.png)

Las doce, con la propiedad que une cada lado (la misma en el origen y en el destino):

| Relación | Origen → Destino | Propiedad |
| --- | --- | --- |
| `trabaja_en` | Gestor → Oficina | `oficina_id` |
| `asignado_a_oficina` | Cliente → Oficina | `oficina_id` |
| `gestionado_por` | Cliente → Gestor | `gestor_id` |
| `pertenece_a` | Cuenta → Cliente | `cliente_id` |
| `vinculada_a` | Tarjeta → Cuenta | `cuenta_id` |
| `del_titular` | Tarjeta → Cliente | `cliente_id` |
| `pagada_con` | Transaccion → Tarjeta | `tarjeta_id` |
| `realizada_en` | Transaccion → Comercio | `comercio_id` |
| `generada_por` | Alerta → Transaccion | `transaccion_id` |
| `sobre_tarjeta` | Alerta → Tarjeta | `tarjeta_id` |
| `afecta_a` | Alerta → Cliente | `cliente_id` |
| `revisa` | Revision → Alerta | `alerta_id` |

**Comprobación.** Con **Export** se descarga la ontología en un archivo `.rdf`, y [`scripts/comprobar_ontologia.py`](../../scripts/comprobar_ontologia.py) lo compara con el modelo. El 3 de diciembre: nueve entidades y doce relaciones, todo coincide. La exportación está en [`ontologia/exportada/Ontology_Bretema.rdf`](../../ontologia/exportada/Ontology_Bretema.rdf).

```
RELACIONES
  OK     trabaja_en           Gestor -> Oficina
  OK     asignado_a_oficina   Cliente -> Oficina
  ...
Todo coincide con el modelo.
```

### 6. Generar el grafo

**Home › Manage graph** abre **Configure Graph**. Las nueve entidades salen marcadas y aptas (**Eligible**), y la vista previa dibuja el grafo que se va a crear.

![Configure Graph: nueve entidades aptas y la vista previa del grafo](../../assets/capturas/73-ontologia-configurar-grafo.png)

Que las nueve sean aptas confirma que cada una tiene su tabla enlazada y su clave definida.

Las relaciones aparecen al desplegar cada entidad con la flecha **>**. El 3 de diciembre salieron como **Ineligible** y **Not mapped**, sin poder marcarse, aunque sus propiedades de unión estaban elegidas y guardadas:

![Gestor desplegado: trabaja_en y gestionado_por como Ineligible y Not mapped](../../assets/capturas/74-ontologia-grafo-relaciones-no-aptas.png)

Por eso el grafo todavía no se ha materializado: se crearía con los nueve nodos y sin relaciones.

Al pulsar sobre **Ineligible** sale el motivo: **No Datasource**, la relación no tiene un origen de datos configurado.

![El aviso No Datasource al pulsar Ineligible en trabaja_en](../../assets/capturas/75-ontologia-relacion-sin-origen-de-datos.png)

Elegir una propiedad en cada lado no basta para el grafo: cada relación necesita además una tabla propia de la que leer las parejas origen-destino. La solución es encender **Use mapping table** en la ficha de la relación y elegir la tabla de la entidad de origen. Para `trabaja_en`: Gestor con su clave `gestor_id`, la tabla `gestores` y Oficina con `oficina_id`; en los dos desplegables **Match with**, las columnas `gestor_id` y `oficina_id`.

![La ficha de trabaja_en con la tabla de mapeo gestores](../../assets/capturas/76-ontologia-relacion-tabla-de-mapeo.png)

Después de guardar, `trabaja_en` ya sale como **Eligible** en **Configure Graph**, marcada y con su flecha en azul en la vista previa. `gestionado_por`, todavía sin tabla, sigue como **Ineligible**:

![Configure Graph: trabaja_en apta y gestionado_por todavía no](../../assets/capturas/77-ontologia-grafo-relacion-apta.png)

Repetido en las otras once relaciones, con la tabla de [ontologia/README.md](../../ontologia/README.md#tabla-de-cada-relación-para-el-grafo). La vista previa ayuda a no dejarse ninguna: las flechas de las relaciones aptas se pintan en azul y las que faltan, en gris. Con once hechas, la única gris era la de Cliente a Gestor (`gestionado_por`):

![Configure Graph con once relaciones aptas y gestionado_por pendiente](../../assets/capturas/78-ontologia-grafo-once-de-doce.png)

Y con las doce, todo en azul y todo **Eligible**:

![Configure Graph con las doce relaciones aptas y marcadas](../../assets/capturas/79-ontologia-grafo-doce-relaciones-aptas.png)

Por el camino hubo dos tropiezos, ya corregidos: `revisa` con la tabla `alertas` en lugar de `revisiones` (el desplegable **Match with** no ofrecía `revision_id`) y `asignado_a_oficina` con el destino cambiado a Gestor (lo detectó `scripts/comprobar_ontologia.py` sobre la exportación).

Con **Continue** se pasa al resumen (**Projection summary**), ya con los nueve nodos y todas sus flechas:

![Projection summary con las nueve entidades y las doce relaciones](../../assets/capturas/80-ontologia-grafo-resumen-proyeccion.png)

Unos tres minutos después, el grafo está creado y cargado. Es un elemento propio del área de trabajo; al abrirlo muestra **Nodes (9)**, **Edges (12)** y el aviso de que la carga de datos ha terminado (18:01:16 del 3 de diciembre):

![El grafo materializado: nueve nodos y doce aristas](../../assets/capturas/84-grafo-materializado.png)

**Un aviso sobre el área de trabajo.** Además del grafo (`Ontology_Bretema_graph_…`), Fabric ha creado solo un Eventhouse (`Ontology_Bretema_eh_…`) con su base de datos KQL. Está vacío y ligado a la ontología; no es `Bretema_EH` y no hay que tocarlo.

![El Eventhouse que Fabric crea junto a la ontología, vacío](../../assets/capturas/85-ontologia-eventhouse-automatico.png)

### 7. Crear el agente de datos y probarlo

**New item › Data agent**, con el nombre `AG_Bretema`. Fuente: `Ontology_Bretema`. Instrucciones: las de [ontologia/README.md](../../ontologia/README.md#7-agente-de-datos), pegadas tal cual.

![El agente AG_Bretema con la ontología como fuente y las instrucciones](../../assets/capturas/81-agente-instrucciones.png)

**Primera pregunta**, la de calentamiento: «¿Cuántas alertas abiertas hay y qué oficinas tienen más?». Correcta a la primera: 53 alertas abiertas; Vigo Centro 12, Vigo Bouzas 5 y Ourense Centro 4.

![Respuesta a la primera pregunta: 53 alertas abiertas y las oficinas con más](../../assets/capturas/82-agente-pregunta-alertas-abiertas.png)

**Segunda pregunta**, la clave: «De las tarjetas con fraude confirmado desde el 15 de octubre, ¿en qué comercio coincidieron más en los 60 días anteriores al fraude?». El agente encuentra la **Gasolineira Ponte Alta**:

![Respuesta a la segunda pregunta: Gasolineira Ponte Alta, con 32 transacciones](../../assets/capturas/83-agente-pregunta-ponte-alta.png)

Ninguna alerta dice «Ponte Alta»: para llegar ahí el agente recorre Alerta → Tarjeta → Transaccion → Comercio. La cifra que da es de transacciones (32), no de tarjetas. Es correcta: son las operaciones que hicieron allí 23 de las 27 tarjetas con fraude. Para obtener el «23 de 27» hay que preguntar por tarjetas distintas; la pregunta está en [ontologia/README.md](../../ontologia/README.md#cómo-quedó-3-de-diciembre).

El grafo es opcional; el agente de datos puede trabajar sobre la ontología sin él.

## Resumen de los pasos

Los pasos detallados, con las relaciones, las reglas y las instrucciones del agente, están en [ontologia/README.md](../../ontologia/README.md). En resumen:

1. **New item › Ontology (preview)**, con el nombre `Ontology_Bretema`. Se abre vacía, con tres opciones en **Get started**.

2. **Import ontology** con `ontologia/banco_bretema.ttl`: crea 9 entidades y 12 relaciones con descripciones y sinónimos.

3. Enlaza cada entidad con su tabla según la tabla de arriba (**Bind data › OneLake catalog**). Para Transaccion y Alerta, abre el Eventhouse `Bretema_EH` en lugar del Lakehouse. Si el asistente pide una columna de marca de tiempo, elige `fecha_hora`.

4. Elige la clave de cada entidad y configura las 12 relaciones.
5. Añade las cuatro reglas de negocio.
6. **Grafo**: materialízalo con las entidades del Lakehouse. Las del Eventhouse no entran en el grafo, que solo admite tablas Delta de Lakehouse o bases de datos reflejadas.
7. **Agente de datos** `AG_Bretema` con la ontología como fuente y las instrucciones del README de la ontología.

## Dos variantes, dos ontologías

> **Parte 1 y Parte 2.** En esta demo (Parte 1) se monta la **variante A**, `Ontology_Bretema`, que es la que usan el agente y la consola. La variante B, con el Eventhouse, es la **[Parte 2](../parte-2.md)**: queda descrita, sin montar ni probar todavía.

La ontología admite las dos fuentes: tablas de Lakehouse y tablas de un Eventhouse. La idea inicial era hacer las dos variantes, cada una en su propio elemento Ontology, para enseñar qué se gana y qué se pierde con cada una. El archivo Turtle es el mismo; solo cambia dónde se enlazan Transaccion y Alerta.

| | Variante A · Todo en el Lakehouse | Variante B · Lakehouse y Eventhouse |
| --- | --- | --- |
| Elemento | `Ontology_Bretema` | `Ontology_Bretema_RT` |
| Transaccion y Alerta | Tablas Delta `transacciones` y `alertas` de `Bretema_LH` | Tablas `transacciones` y `alertas` de `Bretema_EH` |
| Resto de entidades | Lakehouse | Lakehouse |
| Qué ganas | Las nueve entidades entran en el grafo: el agente recorre alerta → tarjeta → transacción → comercio | La ontología ve las operaciones del simulador en cuanto llegan |
| Qué pierdes | El tiempo real: el Lakehouse solo tiene el histórico | Transaccion y Alerta quedan fuera del grafo |
| Preguntas del guion | P1 a P8 | P1, P5 y la pregunta sobre la última ráfaga |
| Requisito | Notebook `01_cargar_lakehouse`, que crea también `transacciones` y `alertas` en el Lakehouse | Fases 2 y 3 hechas |

La variante A es la que responde a las preguntas del punto de compromiso. Lo que dice la columna de la variante B no está comprobado aquí: que las entidades del Eventhouse no entren en el grafo es lo que indicaba la documentación cuando se preparó la guía. Quien la monte, que anote lo que diga **Review validation** al materializar el grafo.

## Preguntas para probar el agente

| Pregunta | Respuesta esperada |
| --- | --- |
| ¿Cuántas alertas abiertas hay y qué oficinas tienen más? | 53; Vigo Centro 12, Vigo Bouzas 5, Ourense Centro 4 |
| De las tarjetas con fraude confirmado desde el 15 de octubre, ¿en qué comercio coincidieron más en los 60 días anteriores? | Gasolineira Ponte Alta, 23 de 27 |
| ¿Cuántas operaciones ha hecho en la última hora la tarjeta de la última ráfaga y en qué comercios? | La anunciada por el simulador. Es la pregunta de la [Parte 2](../parte-2.md); en la Parte 1 se responde con KQL (`fn_rafagas`) |

Más preguntas y respuestas en el [guion de la demo](../guion-demo.md).

## Qué apuntar en la bitácora

- El resumen de la importación del Turtle: cuántos elementos quedaron como *Preserved*, *Fixed automatically* o *Not supported*.
- Si el enlace con el Eventhouse pidió columna de tiempo y cómo se comportó.
- En la Parte 2 (variante B), qué entidades marca el grafo como no aptas.
- Las respuestas reales del agente a cada pregunta.

## Para saber más

Documentación oficial en Microsoft Learn:

- [¿Qué es Fabric IQ?](https://learn.microsoft.com/fabric/iq/overview?wt.mc_id=studentamb_637257)
- [¿Qué es la ontología (preview)?](https://learn.microsoft.com/fabric/iq/ontology/overview?wt.mc_id=studentamb_637257)
- [Qué es el agente de datos de Fabric](https://learn.microsoft.com/fabric/data-science/concept-data-agent?wt.mc_id=studentamb_637257)
- [Crear un agente de datos](https://learn.microsoft.com/fabric/data-science/how-to-create-data-agent?wt.mc_id=studentamb_637257)

Siguiente: [Fase 7 · Fabric App](07-fabric-app.md)
