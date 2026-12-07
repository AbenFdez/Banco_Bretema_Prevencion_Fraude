# Ontología `Ontology_Bretema`

La ontología describe el negocio del banco con los términos que usa el equipo de fraude. Los datos se quedan en el Lakehouse: la ontología solo los enlaza. Sobre ella trabajan el grafo y el agente de datos.

```mermaid
flowchart LR
    Gestor -- trabaja_en --> Oficina
    Cliente -- asignado_a_oficina --> Oficina
    Cliente -- gestionado_por --> Gestor
    Cuenta -- pertenece_a --> Cliente
    Tarjeta -- vinculada_a --> Cuenta
    Tarjeta -- del_titular --> Cliente
    Transaccion -- pagada_con --> Tarjeta
    Transaccion -- realizada_en --> Comercio
    Alerta -- generada_por --> Transaccion
    Alerta -- sobre_tarjeta --> Tarjeta
    Alerta -- afecta_a --> Cliente
    Revision -- revisa --> Alerta
```

Antes de empezar tienen que estar hechas las fases 1 y 2 de la [guía paso a paso](../docs/paso-a-paso/README.md): las tablas estáticas en el Lakehouse `Bretema_LH` y el histórico en el Eventhouse `Bretema_EH`. Se sigue el patrón del tutorial de Microsoft: entidades estáticas desde el Lakehouse y las que llegan en tiempo real desde el Eventhouse.

## 1. Crear el elemento

En el área de trabajo, **New item › Ontology (preview)**, con el nombre `Ontology_Bretema`. Si no aparece o da error, revisa los ajustes del tenant en [docs/configuracion-fabric.md](../docs/configuracion-fabric.md).

![La ontología Ontology_Bretema recién creada, vacía: explorador sin entidades ni relaciones y las tres opciones de Get started](../assets/capturas/60-ontologia-vacia.png)

La ontología se abre vacía, con un aviso de que es la **experiencia nueva** de Ontology:

- **Explorer**, a la izquierda: **Overview** (reglas y propiedades compartidas) y **Ontology**, con los tipos de entidad y de relación, todavía sin ninguno.
- **Get started**, en el centro, ofrece tres caminos: **Start with Ontology agent** (un agente de IA guía la creación), **Import ontology** (subir un archivo de ontología que ya existe) y **Learn more**.
- La barra superior permite añadir un tipo de entidad a mano (**Add entity type**), abrir el agente (**Ontology agent**) y gestionar el grafo (**Manage graph**).

En esta demo se usa **Import ontology**: el vocabulario del banco ya está escrito en `banco_bretema.ttl`.

## 2. Importar las entidades y relaciones

1. Con la ontología **vacía**, pulsa la tarjeta **Import ontology** de **Get started**. La importación solo se ofrece en una ontología sin contenido.
2. Selecciona `banco_bretema.ttl`, de la carpeta `ontologia/` del repositorio, y confirma.
3. Si aparece un resumen de la importación, revísalo antes de cerrarlo.

![La ontología Ontology_Bretema tras importar el Turtle: el explorador con los nueve tipos de entidad y el lienzo con las entidades unidas por sus relaciones](../assets/capturas/61-ontologia-importada.png)

Qué se ve después de importar:

- **Explorer › Entity Types:** los **9 tipos de entidad**, en el orden del archivo: Oficina, Gestor, Cliente, Cuenta, Tarjeta, Comercio, Transaccion, Alerta y Revision.
- **Explorer › Relationship Types:** los **12 tipos de relación** (`trabaja_en`, `asignado_a_oficina`, `gestionado_por`…).
- **El lienzo**, en la vista **Full ontology**: cada entidad es una caja y cada relación una flecha con su nombre. Abajo indica cuántas entran en el encuadre (*Visible: 8 of 9 entities | 12 of 12 relationships*); el minimapa de la esquina sirve para moverse.
- Las otras dos vistas: **Neighborhood** muestra solo lo que rodea a la entidad seleccionada e **Inheritance**, la jerarquía entre tipos, que aquí no hay.
- En la barra aparecen opciones nuevas: **Add relationship**, **View Entity Type details** y **Export**.

Esto es el **modelo**, no los datos: todavía no hay propiedades ni filas. Lo que dibuja el lienzo son los tipos (qué es un cliente, qué es una tarjeta, cómo se relacionan), no los 2.400 clientes ni las 3.236 tarjetas. Los datos llegan al enlazar cada entidad con su tabla.

El archivo no trae propiedades: aparecen en el paso siguiente, con el nombre y el tipo de cada columna. Los nombres van sin tildes para evitar errores de validación; las formas con tilde están como sinónimos.

## 3. Enlazar cada entidad con su tabla

Se repite con cada entidad. El ejemplo es **Oficina**, tal como se hizo el 30 de noviembre.

**a) Abrir Bind data.** En el **Explorer**, pasa el ratón por la entidad, pulsa los tres puntos **…** y elige **Bind data**. La ruta de arriba pasa a ser *Home › Oficina › Bind data*.

![Pantalla inicial de Bind data de Oficina: sin orígenes ni propiedades, y la tarjeta OneLake catalog](../assets/capturas/62-ontologia-bind-data-inicio.png)

A la izquierda están **Data sources** (los orígenes de la entidad) y **Properties** (sus propiedades), los dos vacíos. **Create** sale en gris.

**b) Elegir la tabla.** Pulsa **OneLake catalog**, elige el Lakehouse `Bretema_LH` (el de tipo *Lakehouse*, no su punto de conexión SQL) y, dentro de **Schemas › dbo**, la tabla de la entidad.

![La tabla oficinas añadida como origen de datos de la entidad, marcada como Primary](../assets/capturas/63-ontologia-origen-oficinas.png)

El catálogo enseña solo las diez primeras tablas del esquema, por orden alfabético. `transacciones` es la undécima y no sale: pulsa **Show more Tables**, al final de la lista, o escribe el nombre en **Filter by keyword**.

![El catálogo de OneLake con diez tablas de Bretema_LH y, al final, el enlace Show more Tables](../assets/capturas/67-ontologia-catalogo-tablas.png)

La tabla aparece en **Data sources** como **Primary**: es el origen principal, el que define qué instancias existen. Una entidad puede tener más orígenes, unidos al principal por una columna común; en esta demo hay uno por entidad. **Data preview** enseña las filas.

**c) Revisar las propiedades.** Pulsa **Properties**, a la izquierda.

![Bind data: Properties, con las siete propiedades de Oficina, su columna de origen y su tipo](../assets/capturas/64-ontologia-propiedades-oficina.png)

Fabric propone **una propiedad por columna**, con el mismo nombre y el tipo de la tabla Delta: *String* para los textos y *Double* para las coordenadas. No hace falta cambiar nada. **Property name** es el nombre en la ontología; **Source column**, la columna de la que sale; **Metadata**, etiquetas opcionales; la papelera quita una propiedad.

**d) Crear.** Pulsa **Create**. Se abre la ficha de la entidad, en la pestaña **Configure**.

![Pestaña Configure de la entidad Oficina: propiedades enlazadas a la tabla oficinas, relaciones con Cliente y Gestor, descripción y sinónimos](../assets/capturas/65-ontologia-entidad-oficina.png)

La ficha tiene cuatro bloques:

- **Properties:** las propiedades, con su tipo y la columna de la que sale cada una.
- **Relationships:** la vista **Neighborhood**, con las entidades vecinas. A Oficina llegan `asignado_a_oficina` (desde Cliente) y `trabaja_en` (desde Gestor).
- **Metadata:** la descripción y los sinónimos que venían en el archivo Turtle (*sucursal*, *agencia*, *oficina bancaria*). Es lo que lee el agente de datos para entender una pregunta.
- **Details:** el espacio de nombres y la herencia.

La pestaña **Instances**, junto a **Configure**, enseña las filas reales.

**e) Definir la clave.** En **Properties**, pulsa **Define entity type key** y elige la propiedad de la columna «Clave» de la tabla siguiente. Sin clave no se pueden configurar las relaciones ni generar el grafo.

![Ficha de la entidad Revision con la clave definida: revision_id aparece junto a Entity type key y con un icono de llave en la lista](../assets/capturas/68-ontologia-revision-con-clave.png)

Con la clave definida, **Entity type key** muestra su nombre y la propiedad lleva un icono de llave en la lista. En el ejemplo, Revision: siete propiedades enlazadas a `revisiones`, entre ellas un *Boolean* (`bloquear_tarjeta`) y un *DateTime* (`revisada_en`), y la relación `revisa` hacia Alerta.

**Cómo saber si una entidad está completa:** la ficha tiene que mostrar la clave, tantas propiedades como columnas tiene la tabla y, en **Data source**, el nombre de la tabla correcta. El lienzo no sirve para esto: dibuja el modelo, no los enlaces.

**f) Comprobar las instancias.** Abre la pestaña **Instances**: tienen que verse las filas de la tabla, con una columna por propiedad.

![Pestaña Instances de la entidad Oficina: las oficinas de la tabla, de OF-01 en adelante, con sus siete propiedades](../assets/capturas/66-ontologia-instancias-oficina.png)

Son las 24 oficinas del Lakehouse, leídas a través de la ontología: los datos siguen en la tabla `oficinas`, no se han copiado.

| Entidad | Origen | Tabla | Clave |
| --- | --- | --- | --- |
| Oficina | Lakehouse | `oficinas` | `oficina_id` |
| Gestor | Lakehouse | `gestores` | `gestor_id` |
| Cliente | Lakehouse | `clientes` | `cliente_id` |
| Cuenta | Lakehouse | `cuentas` | `cuenta_id` |
| Tarjeta | Lakehouse | `tarjetas` | `tarjeta_id` |
| Comercio | Lakehouse | `comercios` | `comercio_id` |
| Transaccion | **Eventhouse** | `transacciones` (histórico y tiempo real) | `transaccion_id` |
| Alerta | **Eventhouse** | `alertas` | `alerta_id` |
| Revision | Lakehouse | `revisiones` (solo con la Fabric App) | `revision_id` |

No enlaces `app_alertas` ni `app_movimientos`: son tablas cruzadas para la app y duplicarían conceptos. Revision se enlaza cuando existe la tabla `revisiones`, que crea el notebook `01_cargar_lakehouse` (fase 7 de la guía).

**Alternativa con todo en el Lakehouse:** si ejecutaste el notebook 01, el Lakehouse también tiene `transacciones` y `alertas`. Enlazarlas allí permite meterlas en el grafo, pero sin las operaciones en tiempo real.

Las propiedades que se repiten entre entidades (`nombre`, `estado`, `municipio`, `fecha_hora`…) tienen siempre el mismo tipo, así que no hay conflictos.

## 4. Configurar las relaciones

Las relaciones ya existen tras la importación, pero están sin configurar: la ontología sabe que un gestor *trabaja en* una oficina, pero no qué dato une a cada gestor con la suya. Falta decir qué propiedad de cada lado las une.

**a) Seleccionar la relación.** En el **Explorer**, bajo **Relationship Types**, haz clic en la relación. El lienzo la resalta y en la barra superior aparece un botón nuevo, **View Relationship Type details**.

![La relación trabaja_en seleccionada en el explorador: el lienzo resalta la flecha de Gestor a Oficina y la barra muestra View Relationship Type details](../assets/capturas/69-ontologia-relacion-seleccionada.png)

**b) Abrir su ficha.** Pulsa **View Relationship Type details**.

![Ficha de la relación trabaja_en: origen Gestor, destino Oficina y una propiedad por elegir en cada lado](../assets/capturas/70-ontologia-relacion-trabaja-en.png)

- A la izquierda, el **origen** (*Origin entity type*); a la derecha, el **destino** (*Target entity type*). Ya vienen puestos de la importación.
- En cada lado, **Property 1**, sin elegir: es lo que falta.
- **Use mapping table** se deja en **Off**. Sirve cuando la relación está en una tabla intermedia, y aquí no la hay.
- **Description** trae la pista: *(Gestor.oficina_id = Oficina.oficina_id)*. Cada relación indica en su descripción las dos propiedades que hay que elegir.

**c) Elegir las propiedades y guardar.** En cada lado, despliega **Select a property** y elige la propiedad de la tabla siguiente. La regla es siempre la misma: **la misma propiedad en los dos lados**, y en el destino es su clave. Pulsa **Save**, abajo a la izquierda. No toques **Switch relationship direction** ni **Delete**.

![La relación trabaja_en configurada: oficina_id en Gestor y oficina_id en Oficina, y el botón Save en gris](../assets/capturas/71-ontologia-relacion-configurada.png)

**Save** está en gris mientras no hay nada que guardar: antes de elegir las propiedades y después de haber guardado.

> **Cada relación tiene su propia ficha.** Para configurar la siguiente hay que volver a **Home**, seleccionarla en el **Explorer** y abrir *su* ficha. Los desplegables **Origin entity type** y **Target entity type** no se tocan: si se cambian, no se pasa a otra relación, se modifica la que está abierta. Nos pasó: `trabaja_en` acabó uniendo Revision con Alerta, y hubo que devolverla a Gestor y Oficina.
>
> Antes de elegir nada, comprueba que **Relationship name** es la relación que quieres configurar y que el origen y el destino ya coinciden con la tabla.

**Comprobar el modelo con un archivo.** El botón **Export** de la barra superior descarga la ontología en un archivo `.rdf`. El script [`scripts/comprobar_ontologia.py`](../scripts/comprobar_ontologia.py) lo compara con el modelo esperado: las nueve entidades con su número de propiedades y el origen y el destino de las doce relaciones.

```bash
pip install rdflib
python scripts/comprobar_ontologia.py ~/Downloads/ontology.rdf
```

Así se descubrió que `asignado_a_oficina` había quedado como *Revision -> Alerta* en lugar de *Cliente -> Oficina*. Una vez corregida, el resultado es «Todo coincide con el modelo»; esa exportación está guardada en [`ontologia/exportada/Ontology_Bretema.rdf`](exportada/Ontology_Bretema.rdf), del 3 de diciembre de 2026. El archivo exportado no incluye los enlaces con las tablas, las claves ni las propiedades que unen cada relación: eso se comprueba en Fabric.

De vuelta en **Home**, el lienzo tiene que seguir mostrando las doce relaciones entre las mismas entidades:

![El lienzo después de configurar trabaja_en: Gestor unido a Oficina y el resto de relaciones en su sitio](../assets/capturas/72-ontologia-lienzo-relaciones.png)


Esta es la configuración sencilla, con **Use mapping table** apagado: sirve para la ontología, pero no para el grafo. Si vas a materializar el grafo, configura cada relación con la [tabla del apartado 6](#tabla-de-cada-relación-para-el-grafo).

| Relación | Origen (propiedad) | Destino (propiedad) |
| --- | --- | --- |
| `trabaja_en` | Gestor (`oficina_id`) | Oficina (`oficina_id`) |
| `asignado_a_oficina` | Cliente (`oficina_id`) | Oficina (`oficina_id`) |
| `gestionado_por` | Cliente (`gestor_id`) | Gestor (`gestor_id`) |
| `pertenece_a` | Cuenta (`cliente_id`) | Cliente (`cliente_id`) |
| `vinculada_a` | Tarjeta (`cuenta_id`) | Cuenta (`cuenta_id`) |
| `del_titular` | Tarjeta (`cliente_id`) | Cliente (`cliente_id`) |
| `pagada_con` | Transaccion (`tarjeta_id`) | Tarjeta (`tarjeta_id`) |
| `realizada_en` | Transaccion (`comercio_id`) | Comercio (`comercio_id`) |
| `generada_por` | Alerta (`transaccion_id`) | Transaccion (`transaccion_id`) |
| `sobre_tarjeta` | Alerta (`tarjeta_id`) | Tarjeta (`tarjeta_id`) |
| `afecta_a` | Alerta (`cliente_id`) | Cliente (`cliente_id`) |
| `revisa` | Revision (`alerta_id`) | Alerta (`alerta_id`) |

Si al configurar una relación faltan claves, es que alguna de las dos entidades no tiene clave elegida (paso 3.4).

### Alternativa: hacerlo con el agente de la ontología

El agente de la ontología (**Inicio › Ontology agent**) puede proponer los enlaces. Trabaja en modo **Plan** y aplica en modo **Act**. Úsalo con una o dos entidades cada vez y revisa la propuesta antes de aplicarla. Ejemplo:

```text
Bind the entity type Tarjeta to the table dbo.tarjetas in the lakehouse Bretema_LH of this workspace.
Use all columns as properties with the same names and use tarjeta_id as the entity type key.
Then configure the relationship vinculada_a from Tarjeta (cuenta_id) to Cuenta (cuenta_id).
```

Cambia a **Act** y escribe `Apply the plan`. Es una buena forma de enseñar el agente en la demo, pero para preparar la ontología completa los pasos manuales son más previsibles.

## 5. Reglas de negocio

Las reglas son definiciones en lenguaje natural que se enlazan a entidades y relaciones. La ontología no las ejecuta: son contexto para los agentes y las aplicaciones que la consultan (por ejemplo, con la herramienta MCP `list_ontology_rules`). Créalas en **Inicio › + Add › Rule**, con el nombre, la definición y los elementos enlazados.

**Posible punto de compromiso**
- Definición: Si varias tarjetas con fraude confirmado coinciden en el mismo comercio presencial durante las semanas anteriores al fraude, ese comercio es un posible punto de compromiso y hay que revisar todas las tarjetas que pasaron por él en esas fechas.
- Enlaces: Comercio, Transaccion, Tarjeta, Alerta; relaciones `realizada_en`, `pagada_con`.
- Metadatos: `categoria: fraude-tarjetas`

**Compras presenciales en Portugal**
- Definición: Una compra presencial en Portugal de un cliente con domicilio en Galicia no es por sí sola un indicio de fraude. En los últimos seis meses todas las alertas de País inusual por compras en Portugal se cerraron como falso positivo.
- Enlaces: Alerta, Transaccion, Comercio, Cliente.
- Metadatos: `categoria: falsos-positivos`

**Bloqueo tras fraude confirmado**
- Definición: Cuando una analista registra una revisión de Fraude confirmado con bloquear_tarjeta, la tarjeta de la alerta debe quedar bloqueada. Una tarjeta en estado Activa con una revisión así está pendiente de bloqueo.
- Enlaces: Revision, Alerta, Tarjeta; relaciones `revisa`, `sobre_tarjeta`.
- Metadatos: `categoria: operaciones`

**Prioridad de las alertas**
- Definición: Una alerta tiene prioridad Alta si su puntuación de riesgo es 80 o más, Media si está entre 60 y 79 y Baja si es menor de 60. Las alertas de prioridad Alta se revisan el mismo día.
- Enlaces: Alerta (propiedades `puntuacion_riesgo` y `prioridad`).

## 6. Grafo

El grafo es opcional en la ontología, pero lo necesitan las preguntas que recorren varias relaciones (cliente → tarjeta → transacción → comercio).

1. En **Home**, pulsa **Manage graph**. Se abre **Configure Graph**, con el título *Choose what to project*.

   ![Pantalla Configure Graph: el grafo sin materializar, las nueve entidades marcadas y aptas, y la vista previa con los nodos y sus relaciones](../assets/capturas/73-ontologia-configurar-grafo.png)

   - **Materialization status:** *Graph not materialized*. El grafo todavía no existe. Al lado, **Schedule a refresh** permite programar su actualización.
   - **Entities:** las nueve entidades, con su casilla marcada y el estado **Eligible** (apta). Una entidad es apta cuando tiene su tabla enlazada y su clave definida. En la variante A están todas en el Lakehouse, así que salen las nueve; en la variante B, Transaccion y Alerta, enlazadas al Eventhouse, no serían aptas.
   - **Preview:** cómo quedará el grafo: un nodo por tipo de entidad y una flecha por relación.
2. **Las relaciones no tienen lista propia.** Aparecen al desplegar cada entidad con la flecha **>** que hay a la izquierda de su nombre. Cada relación tiene su casilla, su estado y su origen de datos.

   ![Gestor desplegado en Configure Graph: sus relaciones trabaja_en y gestionado_por con el estado Ineligible, el origen Not mapped y la casilla sin poder marcarse](../assets/capturas/74-ontologia-grafo-relaciones-no-aptas.png)

   El 3 de diciembre, las relaciones salieron como **Ineligible** (no apta) y **Not mapped** (sin mapear), con la casilla en gris, aunque en su ficha tenían elegida y guardada la propiedad de cada lado. Con las relaciones sin marcar, el resumen (**Projection summary**) dibuja los nodos sin ninguna flecha: el grafo se crearía solo con las entidades.

   Al pulsar sobre **Ineligible** se abren los detalles de la validación, con el motivo:

   ![El aviso que sale al pulsar Ineligible en trabaja_en: No Datasource, la relación no tiene un origen de datos configurado](../assets/capturas/75-ontologia-relacion-sin-origen-de-datos.png)

   **No Datasource. This relationship does not have a configured data source.** La relación no tiene un origen de datos propio. Elegir una propiedad en cada lado (con **Use mapping table** apagado) sirve para dibujarla y para que la ontología la entienda, pero el grafo pide además una tabla de la que leer las parejas origen-destino. La documentación de Microsoft lo recoge entre los requisitos: las entidades y las relaciones sin enlace a un origen de datos no son aptas para el grafo.

   **Solución (comprobada el 3 de diciembre con `trabaja_en`):** en la ficha de cada relación, encender **Use mapping table** y elegir como tabla la de la entidad de origen, que es la que tiene las dos columnas.

   ![La ficha de trabaja_en con Use mapping table encendido: Gestor con gestor_id, la tabla gestores en el centro y Oficina con oficina_id](../assets/capturas/76-ontologia-relacion-tabla-de-mapeo.png)

   Los pasos, en la ficha de la relación (**View Relationship Type details**):

   1. Enciende **Use mapping table**. No cambies **Origin entity type** ni **Target entity type**.
   2. A la izquierda, en **Properties** del origen, elige la **clave** de la entidad de origen (`gestor_id` en Gestor). Antes estaba la propiedad de unión (`oficina_id`).
   3. A la derecha, en **Properties** del destino, deja la clave del destino (`oficina_id` en Oficina).
   4. En el centro, en **Mapping table**, elige la tabla de la entidad de origen (`gestores`).
   5. En los dos desplegables **Match with**, elige la columna de esa tabla que corresponde a cada lado: `gestor_id` para Gestor y `oficina_id` para Oficina.
   6. Pulsa **Save**. Mientras falte algún campo, el botón sigue en gris.

   De vuelta en **Manage graph**, la relación sale como **Eligible**, con la casilla marcada y con origen de datos, y en la vista previa su flecha se pinta en azul:

   ![Configure Graph con Gestor desplegado: trabaja_en ya es Eligible y está marcada; gestionado_por, todavía sin tabla, sigue como Ineligible](../assets/capturas/77-ontologia-grafo-relacion-apta.png)

### Tabla de cada relación para el grafo

En este modelo, la clave ajena está siempre en la tabla de la entidad de origen: `gestores` tiene `gestor_id` y `oficina_id`. Por eso la tabla de cada relación es la de su origen.

| Relación | Tabla (**Mapping table**) | Columna del origen | Columna del destino |
| --- | --- | --- | --- |
| `trabaja_en` | `gestores` | Gestor: `gestor_id` | Oficina: `oficina_id` |
| `asignado_a_oficina` | `clientes` | Cliente: `cliente_id` | Oficina: `oficina_id` |
| `gestionado_por` | `clientes` | Cliente: `cliente_id` | Gestor: `gestor_id` |
| `pertenece_a` | `cuentas` | Cuenta: `cuenta_id` | Cliente: `cliente_id` |
| `vinculada_a` | `tarjetas` | Tarjeta: `tarjeta_id` | Cuenta: `cuenta_id` |
| `del_titular` | `tarjetas` | Tarjeta: `tarjeta_id` | Cliente: `cliente_id` |
| `pagada_con` | `transacciones` | Transaccion: `transaccion_id` | Tarjeta: `tarjeta_id` |
| `realizada_en` | `transacciones` | Transaccion: `transaccion_id` | Comercio: `comercio_id` |
| `generada_por` | `alertas` | Alerta: `alerta_id` | Transaccion: `transaccion_id` |
| `sobre_tarjeta` | `alertas` | Alerta: `alerta_id` | Tarjeta: `tarjeta_id` |
| `afecta_a` | `alertas` | Alerta: `alerta_id` | Cliente: `cliente_id` |
| `revisa` | `revisiones` | Revision: `revision_id` | Alerta: `alerta_id` |

Las columnas «del origen» y «del destino» son a la vez la propiedad que se elige en cada lado y la columna que se elige en **Match with**. Cuando las doce estén guardadas, en **Configure Graph** tienen que salir todas como **Eligible**.

### Comprobar las doce antes de materializar

La vista previa de **Configure Graph** lo dice de un vistazo: la flecha de una relación apta y marcada se pinta en **azul**; la de una que no entra en el grafo se queda en **gris**. Con once hechas, la única flecha gris era la de Cliente a Gestor: faltaba `gestionado_por`.

![Configure Graph con Cliente desplegado: cinco relaciones aptas y gestionado_por todavía Ineligible; en la vista previa, la flecha de Cliente a Gestor es la única gris](../assets/capturas/78-ontologia-grafo-once-de-doce.png)

Con las doce guardadas, todas las flechas son azules y todas las relaciones salen como **Eligible** y marcadas:

![Configure Graph con Oficina y Gestor desplegados: todas las relaciones aptas y marcadas, y todas las flechas de la vista previa en azul](../assets/capturas/79-ontologia-grafo-doce-relaciones-aptas.png)

Tres detalles de esta lista:

- Cada relación aparece **dos veces**: bajo su entidad de origen y bajo la de destino. `trabaja_en` sale bajo Gestor y bajo Oficina.
- La columna **Source** de una relación muestra el origen de datos de su tabla de mapeo, que es el de la entidad de origen: «Gestor 2» para `trabaja_en`, «Cliente 2» para `gestionado_por`. Sirve para comprobar que cada relación tiene la tabla correcta.
- Si al elegir la tabla te equivocas (por ejemplo `alertas` en lugar de `revisiones` para `revisa`), el desplegable **Match with** no ofrece la columna que buscas. Es la señal de que la tabla no es esa.

3. Con las entidades y las relaciones marcadas, pulsa **Continue**. En **Projection summary**, comprueba que la vista previa muestra las flechas y pulsa **Materialize**. Con estos datos debería tardar pocos minutos.

   ![Projection summary: las nueve entidades y sus relaciones, todas aptas, y el grafo con todas las flechas](../assets/capturas/80-ontologia-grafo-resumen-proyeccion.png)

   En este resumen las casillas ya no se pueden cambiar. Mientras el grafo se crea, la pantalla muestra abajo los botones **Done** (en gris) y **Back**.
4. Espera a que termine. El grafo es un elemento propio del área de trabajo, con el nombre de la ontología seguido de `_graph_` y un identificador. Al abrirlo, el aviso verde confirma la carga:

   ![El elemento de grafo ya cargado: nueve nodos, doce aristas y el aviso de que la carga de datos ha terminado](../assets/capturas/84-grafo-materializado.png)

   - **Data load completed** y *The graph is successfully backed by the ontology*: el grafo está creado a partir de la ontología y con los datos cargados.
   - **Components:** **Nodes (9)** y **Edges (12)**, las nueve entidades y las doce relaciones.
   - **Manage in Ontology** vuelve a la ontología; **Query** permite consultar el grafo; **Load data** vuelve a cargar los datos.

   El 3 de diciembre tardó unos tres minutos: el resumen se revisó a las 17:58 y la carga terminó a las 18:01:16.

El grafo es opcional: la ontología y su agente funcionan sin él, y el agente solo lo usa cuando mejora la respuesta. Si las relaciones no llegan a ser aptas, se puede seguir con el agente de datos sin materializarlo.

**Después de cada cambio en los datos** (por ejemplo, tras ejecutar el notebook 02) hay que actualizar el grafo: en **Manage graph**, con la opción de actualizar. También se puede programar desde el área de trabajo, en el elemento de grafo: **… › Schedule**. No programes refrescos muy frecuentes: consumen capacidad.

### Elementos que Fabric crea solos

Al crear la ontología, Fabric añade al área de trabajo elementos que nadie ha creado a mano. Llevan el nombre de la ontología, un sufijo y un identificador:

| Elemento | Nombre | Qué es |
| --- | --- | --- |
| Grafo | `Ontology_Bretema_graph_…` | El grafo que se materializa desde **Manage graph**. |
| Eventhouse | `Ontology_Bretema_eh_…` | Un Eventhouse acompañante, con una base de datos KQL del mismo nombre. |

![El Eventhouse que Fabric crea junto a la ontología: vacío, con su base de datos KQL y, en Related elements, la ontología y el Lakehouse](../assets/capturas/85-ontologia-eventhouse-automatico.png)

El 3 de diciembre, ese Eventhouse estaba vacío (0 B, sin ninguna ingesta) y en **Related elements** aparecía ligado a `Ontology_Bretema` y a `Bretema_LH`. La documentación de Microsoft no explica para qué lo usa la ontología. No es `Bretema_EH`, el Eventhouse de la demo. **No hay que borrarlo ni cargar datos en él:** está ligado a la ontología.

En la captura se ha tapado el identificador del nombre.

## 7. Agente de datos

1. **Nuevo elemento › Data agent**, con el nombre `AG_Bretema`.
2. **Add a data source**, busca `Ontology_Bretema` y **Add**.
3. En **Agent instructions** pega estas instrucciones. La primera línea es la que recomienda Microsoft para que las agregaciones funcionen con la ontología.

```text
Support group by in GQL

Eres el asistente del equipo de prevención del fraude de Banco Brétema, un banco con oficinas en Galicia.
Responde siempre en español de España, con frases cortas, y da cifras exactas.
Vocabulario:
- "Alerta abierta" o "pendiente" es una Alerta con estado = 'Abierta'.
- "Fraude confirmado" y "falso positivo" son valores de Alerta.resolucion (alertas cerradas) o de Revision.decision (decisiones de la consola).
- "Decisiones de la consola" o "revisiones" son las entidades Revision; revisada_en es la fecha de la decisión.
- Los importes están en euros (importe_eur).
- "Punto de compromiso" es un comercio por el que pasaron muchas tarjetas que después sufrieron fraude.
Cuando hables de un cliente, di también su oficina. Cuando hables de una tarjeta, da solo sus cuatro últimos dígitos.
Si una pregunta no se puede responder con los datos, dilo en lugar de suponer.
```

4. Prueba las preguntas del [guion](../docs/guion-demo.md). Si las primeras dan «no data», espera unos minutos a que el agente termine de inicializarse.

### Cómo quedó (3 de diciembre)

`AG_Bretema` creado en el área de trabajo `Bretema`, con `Ontology_Bretema` como única fuente y las instrucciones pegadas. El editor de instrucciones trabaja en Markdown: arriba el texto y debajo cómo lo verá el agente. A la izquierda, el explorador muestra las nueve entidades de la ontología; a la derecha, el panel para probarlo.

![El agente AG_Bretema: a la izquierda la ontología con sus entidades, en el centro las instrucciones y a la derecha el panel de pruebas](../assets/capturas/81-agente-instrucciones.png)

El explorador muestra el aviso *No tables selected yet*, pensado para lakehouses y almacenes. Con una ontología como fuente no impide nada: las entidades aparecen marcadas y el agente responde.

**Pregunta 1: ¿Cuántas alertas abiertas hay y qué oficinas tienen más?**

![Respuesta del agente: 53 alertas abiertas; Vigo Centro 12, Vigo Bouzas 5, Ourense Centro 4 y cinco oficinas con 3](../assets/capturas/82-agente-pregunta-alertas-abiertas.png)

Correcta a la primera, en 27 segundos: **53 alertas abiertas**; Vigo Centro 12, Vigo Bouzas 5 y Ourense Centro 4. Añade las cinco oficinas con 3 (Cangas, A Coruña Matogrande, Ourense O Couto, Tui y A Coruña Cantón). Todo coincide con los CSV. Para llegar ahí, el agente recorre Alerta → Cliente → Oficina.

**Pregunta 2: De las tarjetas con fraude confirmado desde el 15 de octubre, ¿en qué comercio coincidieron más en los 60 días anteriores al fraude?**

![Respuesta del agente: Gasolineira Ponte Alta (CO-0188), con 32 transacciones en la ventana de 60 días](../assets/capturas/83-agente-pregunta-ponte-alta.png)

Acierta el comercio, en 32 segundos: **Gasolineira Ponte Alta (CO-0188)**. La cifra que da es **32 transacciones**, no tarjetas. Es correcta: comprobado sobre los CSV, las 23 tarjetas (de las 27 con fraude confirmado) hicieron 32 operaciones en Ponte Alta en esos 60 días. Para que el agente dé el «23 de 27» de la historia, hay que pedirle tarjetas distintas:

```text
¿Cuántas tarjetas distintas con fraude confirmado desde el 15 de octubre pasaron por la Gasolineira Ponte Alta en los 60 días anteriores a su fraude? ¿Y cuántas tarjetas con fraude confirmado hay en total desde esa fecha?
```

**El «23 de 27», el 6 de diciembre.** Hecha esa pregunta (escrita a mano, con «en total en esa fecha» en lugar de «desde esa fecha»), el agente acierta la primera cifra y falla la segunda:

![Respuesta del agente: 23 tarjetas distintas pasaron por Ponte Alta; 37 tarjetas con fraude confirmado en total](../assets/capturas/102-agente-23-tarjetas-ponte-alta.png)

| Lo que dice el agente | Lo que hay en los CSV |
| --- | --- |
| 23 tarjetas con fraude confirmado pasaron por Ponte Alta en los 60 días anteriores | 23. Correcto |
| 37 tarjetas con fraude confirmado «desde esa fecha, sin filtrar por comercio» | **27** desde el 15 de octubre. 37 es el total del histórico, de junio a noviembre |

El 37 no es un número inventado: es la cuenta sin el filtro de fecha. Lo que falla es la etiqueta, que dice «desde esa fecha». Una pregunta de control, con la resolución y la fecha dichas de forma explícita, lo deja claro:

```text
¿Cuántas tarjetas distintas tienen alguna alerta con resolución "Fraude confirmado" y fecha de alerta desde el 15 de octubre de 2026? ¿Y cuántas con fecha anterior?
```

![Respuesta del agente a la pregunta de control: 27 tarjetas desde el 15 de octubre de 2026 y 10 con fecha anterior](../assets/capturas/103-agente-pregunta-de-control.png)

**27 y 10**, correcto, en 12 segundos. Para la demo: el «23 de 27» se cuenta en dos preguntas, y las cifras se llevan comprobadas de antemano. El agente no avisa cuando deja caer un filtro.

Bajo cada respuesta, el agente indica la fuente (`Ontology_Bretema`), los pasos y el tiempo. El desplegable **1 step completed** enseña la consulta que ha lanzado.

## Problemas frecuentes

| Síntoma | Causa probable |
| --- | --- |
| La importación no deja seleccionar el archivo | La ontología no está vacía. Crea otra. |
| El detalle de una entidad no muestra datos | Falta acceso al Lakehouse, o la tabla se renombró después de enlazarla. |
| El grafo sale vacío o incompleto | Alguna entidad no tiene clave o está sin enlazar. |
| Las agregaciones del agente no cuadran | Falta `Support group by in GQL` en las instrucciones. |
| El agente no ve las decisiones de la consola | No se ejecutó el notebook 02 o no se actualizó el grafo después. |
| Errores de lenguaje natural en el agente | Dos relaciones con el mismo nombre. En esta ontología todos son distintos. |

Más ayuda: [solución de problemas de ontology](https://learn.microsoft.com/fabric/iq/ontology/resources-troubleshooting?wt.mc_id=studentamb_637257).

## Para saber más

Documentación oficial en Microsoft Learn:

- [¿Qué es la ontología (preview)?](https://learn.microsoft.com/fabric/iq/ontology/overview?wt.mc_id=studentamb_637257)
- [Tutorial de la ontología: introducción y preparación del entorno](https://learn.microsoft.com/fabric/iq/ontology/tutorial-0-introduction?wt.mc_id=studentamb_637257)
- [Enlazar datos en la ontología](https://learn.microsoft.com/fabric/iq/ontology/how-to-bind-data?wt.mc_id=studentamb_637257)
- [Usar el agente de la ontología](https://learn.microsoft.com/fabric/iq/ontology/how-to-use-ontology-agent?wt.mc_id=studentamb_637257)
- [¿Qué es el grafo en Microsoft Fabric?](https://learn.microsoft.com/fabric/graph/overview?wt.mc_id=studentamb_637257)
- [Guía del lenguaje GQL para el grafo de Fabric](https://learn.microsoft.com/fabric/graph/gql-language-guide?wt.mc_id=studentamb_637257)
- [Crear un agente de datos de Fabric](https://learn.microsoft.com/fabric/data-science/how-to-create-data-agent?wt.mc_id=studentamb_637257)
- [Módulo de formación: crear una ontología con Fabric IQ](https://learn.microsoft.com/training/modules/create-ontology-with-fabric-iq/?wt.mc_id=studentamb_637257)
