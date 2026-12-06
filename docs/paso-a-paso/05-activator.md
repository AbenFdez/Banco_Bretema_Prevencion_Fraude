# Fase 5 · Alertas automáticas con Activator

Que alguien mire el panel no basta: cuando aparece una ráfaga, el equipo de fraude tiene que enterarse solo. **Activator** ejecuta una consulta KQL cada pocos minutos y avisa cuando se cumple una condición.

> **Estado a 6 de diciembre de 2026:** regla creada y en marcha (`ACT_Rafagas`, regla «Ráfaga de Fraude»). **Falta comprobar que llega el correo.** Los nombres de los botones son los de Fabric en inglés, tal como estaban ese día.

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
- [ ] Llega el correo, en un máximo de 5 minutos después de una ráfaga. **Sin comprobar todavía.**

## Al terminar: parar la regla

En el queryset, **Add alert** vuelve a abrir el panel **Rules**. Apaga el interruptor **Running** de la regla. Desde el menú **…** de la regla se puede editar, borrar o abrir en Activator.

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
