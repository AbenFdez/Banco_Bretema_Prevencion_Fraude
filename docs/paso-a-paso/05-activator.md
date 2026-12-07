# Fase 5 · Alertas automáticas con Activator

Que alguien mire el panel no basta: cuando aparece una ráfaga, el equipo de fraude tiene que enterarse solo. **Activator** ejecuta una consulta KQL cada pocos minutos y avisa cuando se cumple una condición.

> **Estado a 7 de diciembre de 2026:** regla «Ráfaga de Fraude» creada en `ACT_Rafagas` y probada con el simulador: recibió **15 ráfagas en cuatro tandas**. Queda **guardada y parada**, lista para arrancarla en la demo. La llegada del correo no se comprobó: se decidió dejarlo así. Los nombres de los botones son los de Fabric en inglés, tal como estaban esos días.

## Pasos

1. Arranca el simulador (fase 3): Activator necesita ráfagas nuevas para dispararse.
2. En `Bretema_EH_queryset`, escribe y ejecuta:

   ```kql
   fn_rafagas(10m)
   | project inicio, cliente, oficina, tarjeta_enmascarada, operaciones, importe_total
   ```

   Tiene que devolver al menos una fila. Si sale vacía (*No Rows To Show*), todavía no hay ninguna ráfaga completa en los últimos diez minutos: espera un minuto largo desde el aviso del simulador y vuelve a ejecutar. Si sigue vacía, mira si el simulador está de verdad en marcha.

3. Con el resultado en pantalla, pulsa **Add alert** en la barra del queryset (la documentación lo llama **Set Alert**). Se abre el panel **Add rule**.
4. Rellena la regla:

   | Sección | Campo | Valor |
   | --- | --- | --- |
   | **Details** | Nombre | `Ráfaga de Fraude` |
   | **Monitor** | **Run query every** | `5 minutes` |
   | **Condition** | **Check** | `On each event`: una alerta por cada fila que devuelva la consulta |
   | **Action** | **Select action** | `Email` |
   | | **To** | Tu usuario; lo pone solo |
   | | **Subject** | `Ráfaga de fraude detectada en Banco Bretema` |
   | | **Headline** | `Nueva ráfaga de compras online` |
   | | **Context** | `cliente`, `oficina`, `tarjeta_enmascarada`, `operaciones`, `importe_total` |
   | **Save location** | **Workspace** | `Bretema` |
   | | **Item** | `Create a new item` |
   | | **New item name** | `ACT_Rafagas` |

   ![El panel Add rule relleno: consulta cada 5 minutos, On each event, acción Email con asunto y titular, y las columnas de contexto](../../assets/capturas/59-activator-regla.png)

   En la captura, **New item name** todavía dice *My activator*; se cambió a `ACT_Rafagas` antes de crear. Tres campos vienen con valores por defecto que conviene cambiar: **Subject** (*Activator alert…*), **Headline** (*The condition for… has been met*) y **New item name** (*My activator*). **Context** viene vacío, y es lo que hace útil el aviso: con esas columnas, el correo dice de quién es la tarjeta y cuánto dinero es.

5. **Create**. El panel pasa a **Rules** y muestra el Activator y la regla, con su interruptor en **Running**:

   ![El panel Rules: Bretema / ACT_Rafagas, con la regla Ráfaga de Fraude en Running; de fondo, la fila de la ráfaga que devuelve la consulta](../../assets/capturas/101-activator-regla-en-marcha.png)

También se puede crear la alerta desde el mosaico de ráfagas del Real-Time Dashboard (**Add alert**, en la barra del panel).

## Qué esperar

- **A qué dirección llega.** A la del usuario con el que has entrado en Fabric, que es el que aparece en **To**. Se ve en el icono del perfil, arriba a la derecha. Si esa cuenta no tiene buzón de correo, el aviso no llega a ningún sitio: en ese caso, cambia la acción a un mensaje de Teams o añade otro destinatario.
- **Llegan varios correos.** La consulta mira diez minutos y se ejecuta cada cinco, así que una misma ráfaga puede avisar dos veces. Con el simulador lanzando una ráfaga cada tres minutos, cada ejecución devuelve dos o tres filas.

## Comprobación

- [x] La regla se crea y queda en **Running** (6 de diciembre, hacia las `19:25` UTC).
- [x] La regla recibe las ráfagas: 15 eventos en cuatro tandas, una cada cinco minutos (ver abajo).
- [ ] Llega el correo. **No se comprobó**: se decidió no abrir el buzón. El historial del evento es la prueba de que la regla trabajó.

## Lo que pasó: 15 ráfagas en cuatro tandas

Al día siguiente, el elemento `ACT_Rafagas` (workspace `Bretema`) enseñaba lo que había hecho la regla. Se abre en el evento `Bretema_EH event`, pestaña **Live feed**:

![El Activator ACT_Rafagas: el gráfico de eventos con cuatro tandas la tarde del 6 de diciembre y la tabla Event details con 15 filas, cada una con el cliente y el importe de una ráfaga](../../assets/capturas/104-activator-eventos-recibidos.png)

| Tanda (UTC) | Qué llegó |
| --- | --- |
| `19:25:45` | Roi Novoa Otero, 1.576,64 €: la ráfaga que el simulador había anunciado a las `19:18:53` por ese mismo importe. Y dos filas más que no caben en la captura |
| `19:30:44` | Cuatro ráfagas, entre ellas Rocío Vidal Otero (1.266,48 €) y Carlos Rial Rey (3.251,87 €) |
| `19:35:45` | Rocío Vidal Otero otra vez, Rodrigo Barreiro Pazos (1.006,85 €) y Textil Barreiro, S.L. (1.566,67 €) |
| `19:40:44` | Cinco, entre ellas Rodrigo Barreiro Pazos y Textil Barreiro, S.L. otra vez |

Tres cosas que se leen ahí:

- **La consulta se ejecutó cada cinco minutos**, como estaba configurada, y cada fila que devolvió se convirtió en un evento. Con **On each event**, cada evento dispara la acción.
- **Los duplicados existen.** Rocío Vidal Otero, Rodrigo Barreiro Pazos y Textil Barreiro, S.L. aparecen en dos tandas seguidas: la consulta mira diez minutos y se ejecuta cada cinco. Para una demo no molesta; en producción habría que quedarse solo con las ráfagas nuevas.
- **Después de las `19:40` no hay nada**: se pausó la capacidad.

En la captura están tapadas las columnas `___id` y `___source`, que son identificadores internos.

## Tres tropiezos en la ficha del Activator

Pasaron los tres el 7 de diciembre, al entrar a comprobar si la regla seguía encendida.

**1. «New rule» crea una regla, no abre la que hay.** El botón **New rule** de la pestaña **Live feed** añadió una segunda regla, `Bretema_EH event alert`, con los valores por defecto. Se reconoce porque en la barra tiene **Start** activo y **Stop** en gris: es un borrador que no está en marcha. Para ver una regla que ya existe, se hace clic en ella en el panel **Explorer**, debajo del evento.

**2. «Delete» no está en el panel de la derecha.** El panel **Definition** solo edita la regla. Los botones **Delete**, **Edit details**, **Start**, **Stop** y **Send me a test action** están en la barra de arriba, en la pestaña **Rules**, y actúan sobre la regla seleccionada en el **Explorer**.

**3. Se borró la regla buena en lugar del borrador.** **Delete** actúa sobre lo que esté seleccionado, y pide una sola confirmación. Antes de pulsarlo hay que leer el título de la ficha. No se perdió nada importante: el Activator, el evento y su historial de 15 filas siguieron intactos, y la regla se rehace en dos minutos.

### Rehacer la regla desde el Activator

1. En `Bretema_EH event`, **New rule**. Se abre el panel **Definition** con **Monitor** (el evento), **Condition** (`On every value`) y **Action** (`Email`, con tu usuario en **To**).
2. **Subject**, **Headline** y **Context**, como en la tabla del paso 4.
3. Abajo hay dos botones: **Save** y **Save and start**. Con **Save**, la regla queda guardada y parada.
4. El nombre se cambia con el lápiz que hay junto al título, en la parte central (no en el panel **Definition**).

![La regla Ráfaga de Fraude rehecha: en la barra, Start activo y Stop en gris; a la derecha, el panel Definition con el asunto, el titular y las columnas de contexto; abajo, la vista previa de los avisos](../../assets/capturas/105-activator-regla-rehecha.png)

Abajo, **Action › Emails** enseña cómo saldría cada aviso con los datos que ya hay: cliente, importe, oficina, operaciones y tarjeta.

## Arrancar y parar la regla

Desde el elemento `ACT_Rafagas`: clic en la regla en el **Explorer** y, en la barra de la pestaña **Rules**, **Start** o **Stop**. El botón activo dice en qué estado está: si se puede pulsar **Stop**, está en marcha.

Desde el queryset, **Add alert** abre el panel **Rules** con un interruptor **Running** por regla.

Para la demo: **Start** justo antes de arrancar el simulador y **Stop** al terminar.

> En una F2 esto no es opcional: una consulta cada cinco minutos mantiene el Eventhouse trabajando siempre.

## Qué apuntar en la bitácora

- Cuánto tardó en llegar el primer aviso.
- El texto del aviso, por si quieres cambiarlo para la demo.

## Para saber más

Documentación oficial en Microsoft Learn:

- [¿Qué es Fabric Activator?](https://learn.microsoft.com/fabric/real-time-intelligence/data-activator/activator-introduction?wt.mc_id=studentamb_637257)
- [Alertas de Activator a partir de una consulta KQL](https://learn.microsoft.com/fabric/real-time-intelligence/data-activator/activator-alert-queryset?wt.mc_id=studentamb_637257)
- [Tutorial de Activator con datos de ejemplo](https://learn.microsoft.com/fabric/real-time-intelligence/data-activator/activator-tutorial?wt.mc_id=studentamb_637257)

Siguiente: [Fase 6 · Ontología y agente](06-ontologia.md)
