# Bitácora de la demo

Diario de cómo vamos construyendo la demo: qué se ha hecho, qué se ha decidido y por qué, qué se ha probado y qué falta. La entrada más reciente va arriba.

Para cada sesión nueva, copia la plantilla del final.

---

## 7 de diciembre de 2026 · La Parte 1, montada entera; la demo tendrá Parte 2

**Decisiones**
- *La ontología sobre el Eventhouse será la Parte 2 de la demo.* Ayer se decidió no montar `Ontology_Bretema_RT` ahora; hoy queda como continuación, con su propia página: [Parte 2](parte-2.md). La Parte 1 es todo lo que hay en el repositorio, con la ontología enlazada al Lakehouse.
- *La Parte 2 irá en un repositorio aparte.* Este se queda con la Parte 1 completa y enlazará al nuevo cuando se publique. Aquí solo se anuncia: qué se va a montar y qué preguntas quedan abiertas, sin resolver ninguna.
- *La Parte 2 se anuncia en la portada*, con lo que se va a montar y las preguntas que quedan abiertas. Así la demo tiene continuidad y lo aprendido en la Parte 1 se aprovecha.
- *Todos los enlaces a Microsoft Learn llevan el identificador de Student Ambassador* (`wt.mc_id=studentamb_637257`), y cada guía termina con su apartado **Para saber más**.

**Hecho**
- Nueva página `docs/parte-2.md`. Portada, guía de la fase 6 y estructura del repositorio actualizadas. La guía de la fase 6 decía al principio que Transaccion y Alerta iban al Eventhouse; ahora dice lo que se montó: las nueve entidades en el Lakehouse.
- Enlaces a Microsoft Learn: de 39 a 64, todos con el identificador. Nuevos apartados **Para saber más** en la página de la Parte 2, en `ontologia/README.md` y en `simulador/README.md`, y dos enlaces más en la portada. Las direcciones nuevas se buscaron en Microsoft Learn antes de añadirlas. El único enlace que no lo llevaba, en un archivo del esqueleto de la app, ya lo lleva.
- Nuevo `scripts/comprobar_enlaces_learn.py`: cuenta los enlaces a Microsoft Learn y avisa si alguno no lleva el identificador.

*Fase 5 · Activator, al día siguiente*

1. Decidido no comprobar el correo. La fase se cierra con la regla creada, probada y parada.
2. Abierto el elemento `ACT_Rafagas`. En **Live feed**, el evento `Bretema_EH event` tiene **15 filas** en cuatro tandas del 6 de diciembre: `19:25:45`, `19:30:44`, `19:35:45` y `19:40:44` UTC. La primera incluye a Roi Novoa Otero con 1.576,64 €, la ráfaga que anunció el simulador.
3. Al buscar la regla para ver si seguía encendida, pulsado **New rule**: se creó una segunda regla, `Bretema_EH event alert`, en borrador.
4. Al ir a borrar el borrador, **borrada la regla buena**, «Ráfaga de Fraude». Al final quedaron borradas las dos.
5. Rehecha desde el Activator: **New rule**, asunto, titular y las cinco columnas de contexto, **Save** (no **Save and start**) y nombre cambiado con el lápiz del título. Queda **guardada y parada**.

*Fase 7 · Tres decisiones*

6. En la consola, registradas `AL-00912` (falso positivo, 17:59) y `AL-00928` (escalada al gestor, 18:00). Antes, dos veces, el detalle mostraba `AL-00898` con el filtro **Media** puesto: no se registró nada hasta comprobar la cabecera. Indicadores: 50 pendientes, 2 decididas hoy, 19.307,95 € en revisión.
7. Notebook 02 a las 18:03: `TooManyRequestsForCapacity`, código 430, en la primera celda. **Monitor** (detrás de los tres puntos de la barra izquierda), sin nada en curso. Dos **Run all** más, mismo error.
8. Capacidad **pausada y reanudada** en Azure, y **Run all** una sola vez: la sesión arranca en 5 segundos (18:12:39) y a las 18:13 hay **3 revisiones copiadas a `revisiones`**. Pausar y reanudar resolvió el problema.
9. Grafo recargado con **Load data**: *Data load completed at 07/12/2026, 18:22:01*. 9 nodos y 12 aristas.
10. Pregunta P7 al agente. Primera respuesta: «No hay decisiones registradas hoy». Repetida tal cual: **dos decisiones**, Carmen Quiroga Area (Vigo Bouzas, falso positivo) y Alba Silva Pazos (Vilagarcía de Arousa, escalada al gestor), sin bloqueo. Correcta, en 18 segundos.
11. Pregunta P8: **correcta**, en 17 segundos. La tarjeta terminada en 9588, de `AL-00906`, sigue Activa.

Con esto, **la Parte 1 queda montada entera en Fabric**: las ocho fases, de la 0 a la 7.

**Lo que aprendimos**
- *El historial del Activator vale como prueba.* Sin abrir el correo, la pestaña **Live feed** del evento enseña cuántas veces devolvió filas la consulta, cuándo y con qué datos.
- *Los duplicados de Activator son reales.* Tres clientes aparecen en dos tandas seguidas: la consulta mira diez minutos y se ejecuta cada cinco.
- *En Activator, **New rule** crea; no abre.* Y **Delete** actúa sobre la regla seleccionada en el **Explorer**, con una sola confirmación. Antes de borrar, leer el título.
- *Una regla se puede guardar sin arrancarla* (**Save** frente a **Save and start**). Es el estado bueno para una F2 entre sesiones.
- *En la consola, el filtro no cambia la alerta abierta.* Dos sustos en dos días. Es un fallo de diseño de la app, no de quien la usa: queda como mejora pendiente.
- *En una F2, Spark se llena con nada.* El error 430 no dice qué lo ocupa, y **Monitor** tampoco lo enseñó. Pulsar **Run all** varias veces lo empeora. Se resolvió pausando y reanudando la capacidad; qué ocupaba Spark queda sin identificar.
- *El agente contesta «no hay nada» antes de contestar bien.* Segunda vez con datos recién llegados (la primera, el día 4). Repetir la pregunta sin cambiarla basta. No sabemos qué hay detrás: puede ser el grafo terminando de cargar o alguna caché del agente.
- *«Hoy» es hoy.* El agente dejó fuera la decisión del día 4, y está bien que lo haga. En la demo las tres se registran el mismo día.
- *La recarga del grafo del día 4 terminó bien.* Lo dice **Monitor**: `Ontology_Bretema_graph_…`, 04/12 a las 21:08, **Succeeded**.
- *La documentación sí contempla la mezcla de la Parte 2.* El Eventhouse figura entre los orígenes que la ontología puede enlazar, y el agente de la ontología dice usar KQL para lo enlazado a un Eventhouse, SQL para el Lakehouse y GQL para recorrer relaciones. Está leído, no probado.

**Capturas**
- `assets/capturas/104-activator-eventos-recibidos.png`: las 15 ráfagas recibidas por Activator (identificadores tapados).
- `assets/capturas/105-activator-regla-rehecha.png`: la regla rehecha, guardada y parada (nombre de la destinataria tapado).
- `assets/capturas/106-consola-tres-decisiones.png`: las tres decisiones en la consola (cuenta tapada).
- `assets/capturas/107-notebook-limite-de-spark.png`: el error 430 del notebook 02.
- `assets/capturas/108-monitor-sin-actividad.png`: **Monitor** sin nada en curso (nombres e identificadores tapados).
- `assets/capturas/109-notebook-tres-revisiones.png`: el notebook 02 con las tres revisiones (nombre y cuenta tapados).
- `assets/capturas/110-grafo-recarga-completada.png`: el grafo con la recarga completada.
- `assets/capturas/111-agente-decisiones-de-hoy.png`: la pregunta P7, con la respuesta vacía y la correcta.
- `assets/capturas/112-agente-tarjeta-sigue-activa.png`: la pregunta P8 (identificador de la revisión tapado).

**Pendiente (Parte 1)**
- [x] Activator: regla comprobada y parada. El correo, sin comprobar por decisión.
- [x] Las dos decisiones en la consola y el notebook 02.
- [x] Recargar el grafo y hacer las preguntas P7 y P8 al agente.
- [ ] Mejora de la app: que el filtro no deje abierta una alerta que no está en la lista.
- [ ] Panel: alinear los indicadores; la actualización automática, el día de la demo.
- [ ] Ensayo completo con el guion.
- [ ] Presentación, al final.

---

## 6 de diciembre de 2026 · Ráfagas en directo, el panel, los cortes del simulador y Activator

**Hecho, en orden**

1. Reanudada la capacidad en Azure.
2. En una terminal nueva de VS Code, dentro de la carpeta del repositorio, lanzado el comando que espera la clave. En Fabric, `Bretema_ES` › `CustomEndpoint-Source` › **Details** › **Event Hub** › **SAS Key Authentication**: primero el ojo y después el icono de copiar de **Connection string-primary key**. A la primera: «Clave recibida: 221 caracteres».
3. Simulador en marcha a las 19:33 (`18:33` UTC), 30 minutos, en esa misma terminal. A las `18:34:17` UTC anuncia la primera ráfaga: 3 compras online por 1.926,53 € con la tarjeta `TJ-001250` (`**** 5062`), de Rocío Vidal Otero, oficina Vigo Centro.
4. En `Bretema_EH_queryset`, a las `18:36` UTC, `fn_rafagas(15m)`: **una fila**, con esa misma tarjeta, la clienta `CL-00915` y la oficina Vigo Centro. Las compras van de las `18:34:40` a las `18:34:58`.
5. Subido al repositorio el primer cambio del día (capturas 50 y 51).
6. Consulta B6 a las `18:44` UTC, con el simulador diez minutos en marcha: **cuatro ráfagas**, las cuatro con `paso_por_ponte_alta = true` y su visita a la gasolinera entre el 4 y el 9 de octubre. La primera fila da 3 operaciones y 1.926,53 €: lo mismo que el aviso.

*Fase 4 · El panel en tiempo real*

7. Creado el Real-Time Dashboard `Fraude en directo` (**+ New item** › **Real-Time Dashboard**) y conectado a `Bretema_EH` desde **Add data source** › **Suggested from the Workspace**. En la misma lista sale el Eventhouse vacío de la ontología.
8. Primer mosaico, **Stat**, con la consulta de operaciones del intervalo: 1.995 a las `18:50` UTC. El editor del mosaico tiene las pestañas **Data** y **Visual setup**, el **Query editor** y los botones **Apply** y **Discard**.
9. Otros dos indicadores: importe aprobado (274.293,57 €) y alertas de prioridad alta (50).
10. Gráfico de áreas de operaciones por minuto y canal, y tabla de ráfagas detectadas. Panel guardado con **cinco mosaicos** poco antes de las `19:00` UTC: 2.637 operaciones, 290.849,43 €, 52 alertas de prioridad alta y **9 ráfagas**.
11. Subido al repositorio el segundo cambio del día (capturas 52 a 56).
12. Decisión: **el panel se queda en cinco mosaicos**. Los otros cuatro se hacen igual y no enseñan nada nuevo; quedan como opcionales.

*El simulador se corta*

13. Al preparar la fase 5, `fn_rafagas(10m)` salía vacía a las `19:08` UTC. La terminal del simulador lo explicó: la ejecución de las 19:34 no había terminado sus 30 minutos, **se había cortado** con `ConnectError … [Errno 8] nodename nor servname provided, or not known`, el mismo error del día 4. Por el panel, el corte fue entre las `18:53` y las `18:58` UTC, a los 22 minutos de arrancar. La capacidad estaba encendida.
14. Relanzado a las `19:10` UTC: falla al conectar, con el mismo error.
15. Comprobación desde esa terminal a las `19:14` UTC, sin enseñar la clave: conectan internet, Fabric y el Eventstream por los puertos 5671 y 443. El fallo es intermitente.
16. Cambiado el simulador para que **reintente solo** al perder la conexión (cinco minutos por defecto, opción `--reintentar`) y añadido `scripts/comprobar_conexion_eventstream.py` con esa comprobación. Subido como tercer cambio del día.
17. Simulador relanzado a las `19:18` UTC: arranca a la primera y anuncia una ráfaga de 4 compras por 1.576,64 € con la tarjeta `TJ-001823`, de Roi Novoa Otero, oficina Vigo Bouzas.

*Fase 5 · Activator*

18. Con esa fila en `fn_rafagas(10m)`, **Add alert** en el queryset. Regla «Ráfaga de Fraude»: cada 5 minutos, **On each event**, acción **Email** con asunto, titular y cinco columnas de contexto, guardada en un Activator nuevo, `ACT_Rafagas`. Creada hacia las `19:25` UTC; queda en **Running**.
19. El correo no se llegó a comprobar: queda para otro momento.

*El agente y el «23 de 27»*

20. Pregunta de las tarjetas distintas, a las `19:32` UTC: el agente da **23** para Ponte Alta (correcto) y **37** como total «desde esa fecha» (incorrecto: son 27; 37 es el total del histórico).
21. Pregunta de control, con la resolución y la fecha explícitas: **27 y 10**, correcto, en 12 segundos.
22. En la consola, con el filtro **Media** puesto, el detalle seguía mostrando `AL-00898` (alta, 96 puntos) con **Falso positivo** marcado. No se llegó a registrar nada. Las dos decisiones del guion quedan pendientes.
23. Decisión de alcance: **la variante B de la ontología no se monta en esta demo**; se deja para otra. Con eso, lo que queda es comprobar el correo de Activator, las dos decisiones de la consola con sus preguntas al agente, los retoques del panel y el ensayo. La presentación se hará al final.

**Lo que aprendimos**
- *El camino completo funciona sin tocar nada.* El destino del Eventstream configurado el día 4 siguió guardando dos días después, tras pausar y reanudar la capacidad. Solo hubo que capturar la clave y arrancar el simulador.
- *La ráfaga llega un poco después del aviso.* El simulador la anuncia entera y luego envía sus compras separadas entre 8 y 25 segundos. Esta vez la primera llegó 23 segundos después del aviso. La función pide tres compras como mínimo, así que la ráfaga no existe para `fn_rafagas` hasta que llega la tercera: entre 24 y 75 segundos después del aviso. En la demo, tras el aviso conviene esperar un minuto largo antes de ejecutarla.
- *El corte del simulador no era la pausa de la capacidad.* Era la primera sospecha para el corte del día 4, y así quedó escrito en el primer cambio de hoy. Horas después volvió a pasar con la capacidad encendida, así que esa explicación queda descartada como causa única. Lo que sabemos: el ordenador deja de resolver el nombre del servidor del Eventstream durante unos minutos y luego vuelve. Lo que no sabemos: por qué. Los dos cortes llegaron a los 25 y a los 22 minutos de envío; con dos casos no se puede decir si es casualidad.
- *No dar por terminado lo que no se ha visto terminar.* Se dio por hecho que el simulador había acabado sus 30 minutos porque la terminal había cambiado de nombre. Había fallado unos minutos antes. La línea que lo confirma es `Fin: N operaciones enviadas`, y hay que buscarla.
- *Un programa de demo no puede rendirse al primer corte.* El simulador enviaba un lote por segundo y, si uno fallaba, terminaba. Ahora reintenta durante cinco minutos y sigue.
- *Las pistas estaban en el panel.* El gráfico acababa en las 18:55 y en la tabla faltaba la ráfaga de esa hora. Se leyó como «el minuto en curso, incompleto».
- *La regla de ráfagas también salta con clientes normales.* De las nueve ráfagas del panel, siete son del simulador (una cada tres minutos, de 1.900 € a 2.600 €, todas de tarjetas que pasaron por Ponte Alta) y dos no: tres compras online pequeñas de dos clientes de Lalín, por 291,22 € y 101,24 €. El simulador solo lanza ráfagas sobre tarjetas de Ponte Alta, así que esas dos salen del tráfico normal. Es el falso positivo de la historia, visto en directo, y la columna `paso_por_ponte_alta` es lo que lo distingue.
- *Una ráfaga puede crecer después de verla.* La de Silvia Fernández Barreiro tenía 3 compras y 1.787,60 € a las `18:44` y 4 compras y 1.903,56 € en el panel: la cuarta compra llegó después de la primera consulta.
- *El panel de Fabric ha cambiado respecto a la guía.* El botón es **Add visual**, no «Agregar mosaico»; el origen se elige de una lista de sugeridos; y los parámetros `_startTime` y `_endTime` ya vienen con el selector **Time range** (**Last 1 hour** por defecto). La guía de la fase 4 está reescrita con lo que se ve hoy.
- *Los mosaicos nacen pequeños.* Recién creados salen estrechos y con el título cortado; hay que ensancharlos y colocarlos a mano.
- *El agente deja caer filtros sin avisar.* Con dos cuentas en una pregunta, aplicó la fecha a la primera y no a la segunda, y etiquetó el resultado como si la hubiera aplicado. Segunda vez que da una respuesta equivocada con total seguridad (la primera, el día 4). Las cifras de la demo se llevan comprobadas, y las preguntas, de una en una.
- *En la consola, cambiar el filtro no cambia la alerta abierta.* El detalle de la derecha sigue en la última alerta seleccionada. Antes de registrar una decisión hay que mirar el identificador de la cabecera.
- *Activator trae valores por defecto que hay que cambiar*: el asunto, el titular y el nombre del elemento («My activator»). Y el contexto viene vacío.
- *El orden seguro para la clave funciona.* Pegar primero el comando que espera y copiar después la clave, con el ojo pulsado: sin reintentos.

**Probado**
- *Coincidencia entre el aviso y la función*: misma tarjeta (`TJ-001250`, `**** 5062`), misma clienta y misma oficina. La columna `minutos` da 0,3, que son los 18 segundos entre la primera compra y la última.
- *Operaciones e importe de la ráfaga*: la consulta B6 da 3 operaciones y 1.926,53 €, igual que el aviso del simulador.
- *Cadencia de las ráfagas*: las siete con Ponte Alta empiezan a las 18:34, 18:37, 18:40, 18:43, 18:46, 18:49 y 18:52 UTC. Una cada tres minutos, el valor por defecto de `--cada-fraude`.
- *Volumen*: 1.995 operaciones a los 16 minutos y 2.637 a los 21, unas 120 por minuto.
- *Sin comprobar*: el indicador de alertas de prioridad alta (52) contra una cuenta hecha aparte, y el nombre exacto de las opciones de **Visual setup**, de las que no hay captura.
- *Reintento del simulador*, con un cliente de pruebas que falla a voluntad: se recupera tras tres cortes y envía los eventos una sola vez; con `--reintentar 0` falla a la primera; un error de autenticación no se reintenta; un corte más largo que el plazo termina con el error. Con la librería real contra una dirección que no existe: avisa, reintenta y termina al agotar el plazo. Los avisos no enseñan el nombre del servidor. **Sin comprobar en un corte real.**

**Capturas**
- `assets/capturas/50-simulador-rafaga-anunciada.png`: la terminal con la clave recibida, el simulador en marcha y el aviso de la ráfaga.
- `assets/capturas/51-eventhouse-rafaga-detectada.png`: `fn_rafagas(15m)` en el Eventhouse, con la fila de la ráfaga.
- `assets/capturas/52-eventhouse-rafagas-ponte-alta.png`: la consulta B6, con cuatro ráfagas y su paso por Ponte Alta.
- `assets/capturas/53-panel-origen-de-datos.png`: el panel recién creado y el menú **Add data source** (identificador del Eventhouse de la ontología tapado).
- `assets/capturas/54-panel-primer-mosaico.png`: el editor del primer mosaico.
- `assets/capturas/55-panel-tres-indicadores.png`: los tres indicadores recién creados.
- `assets/capturas/56-panel-fraude-en-directo.png`: el panel con los cinco mosaicos.
- `assets/capturas/57-simulador-error-de-conexion.png`: el final del error de conexión en la terminal.
- `assets/capturas/58-simulador-diagnostico-conexion.png`: la comprobación de conexión, con todo conectando cuatro minutos después del fallo.
- `assets/capturas/59-activator-regla.png`: el panel **Add rule** relleno (nombre de la destinataria tapado; el nombre del elemento se cambió a `ACT_Rafagas` antes de crear).
- `assets/capturas/101-activator-regla-en-marcha.png`: el panel **Rules** con la regla en marcha.
- `assets/capturas/102-agente-23-tarjetas-ponte-alta.png`: el agente responde 23 y 37.
- `assets/capturas/103-agente-pregunta-de-control.png`: el agente responde 27 y 10.

**Pendiente**
- [x] Anotar `operaciones` e `importe_total` de la ráfaga. Hecho con la consulta B6.
- [ ] Panel: alinear los indicadores y activar la actualización automática antes de la demo. Los mosaicos 5, 6, 7 y 9 quedan como opcionales.
- [ ] Simulador: ver el reintento actuar en un corte real, y averiguar la causa de los cortes (probar con otra red y sin VPN, si la hay).
- [x] Fase 5: crear la alerta de Activator sobre `fn_rafagas(10m)`. Hecho.
- [ ] Fase 5: comprobar que llega el correo, con su captura y la hora. Si la cuenta no tiene buzón, cambiar la acción.
- [ ] Confirmar que la regla de Activator quedó parada al terminar la sesión.
- [x] Hacer al agente la pregunta de tarjetas distintas (23 de 27). Hecho, con la pregunta de control.
- [ ] Crear el conjunto de consultas `KQL_Fraude` con `kql/03_consultas_demo.kql`.
- [ ] Anotar qué mapeo quedó en el destino del Eventstream (`transacciones_json` o `transacciones_mapping`).
- [ ] Lo que sigue pendiente del día 4: las otras dos decisiones en la consola, la pregunta de tarjetas distintas al agente, la recarga del grafo y los notebooks 01 y 03.
- [x] La variante B de la ontología: **decidido no montarla en esta demo.** Queda descrita en la guía de la fase 6 para otra ocasión. La fase 6 se da por hecha con la variante A.
- [ ] Ensayo completo de la demo con el guion.

---

## 4 de diciembre de 2026 · Fase 7 cerrada y fase 3 en directo

**Hecho, en orden**

1. Reanudada la capacidad en Azure.
2. Buscada la consola en el área de trabajo. Costó dos intentos: hay cuatro elementos relacionados y tres se llaman igual. Primero se abrió el punto de conexión SQL de la app (el día anterior, la SQL database). El panel de navegación de **Workspaces** aclara la estructura: la app arriba y, colgando de ella, la SQL database, su punto de conexión SQL y la API `Consola_de_alertas_gql`.
3. Abierta la consola: 53 alertas pendientes, como el día anterior.
4. Rellenado el formulario de decisión de `AL-00906`: **Fraude confirmado**, bloqueo de la tarjeta `**** 9588` y un comentario.
5. Primer intento de guardar, a las 20:20: *Network error: Load failed*. La decisión no se guardó.
6. Segundo intento, a las 20:24: guardada. La consola muestra «Decisión registrada · AL-00906: fraude confirmado, con bloqueo de tarjeta», la alerta sale de la cola y aparece en **Decididas en la consola**, una sola vez.
7. Fusionada en `main` la rama `docs/enlaces-learn`, que estaba pendiente en GitHub: sección «Para saber más» con enlaces a Microsoft Learn en las ocho guías de fase y «Aprende Fabric» en la portada. Antes se comprobaron los 35 enlaces, uno a uno: todos abren la página que anuncian.
8. Creado en `Bretema_LH` el **acceso directo** a la tabla `RevisionAlertas` de la SQL database de la app (**Tables › dbo › New table shortcut › Microsoft OneLake**). La vista previa muestra una fila, la decisión sobre `AL-00906`.
9. Importado el notebook `02_sincronizar_revisiones` y conectado a `Bretema_LH` (**Add data items › From OneLake catalog**). Primera ejecución con **Run all**, a las 20:53: la celda que copia los datos falla con *No default context found, please attach a lakehouse before running spark sql queries with partial namespaces*, y la siguiente queda cancelada.
10. El menú del Lakehouse en el explorador del notebook solo ofrece **Refresh** y **Remove**; no deja marcarlo como predeterminado. Añadida al principio una celda `%%configure -f` con `defaultLakehouse: Bretema_LH`.
11. Segunda ejecución, a las 21:03: correcta. «1 revisiones copiadas a revisiones», y la consulta final muestra la decisión sobre `AL-00906` con su tipo, *Ráfaga de operaciones*. La tabla `revisiones` del Lakehouse ya tiene la decisión de la consola.
12. Lanzada la recarga del grafo desde **Load data**, en el elemento `Ontology_Bretema_graph_…`. A las 21:11 mostraba *Data load is in progress*. No se llegó a capturar el aviso de carga terminada.
13. Pregunta P7 al agente, a las 21:12: responde que **no hay ninguna decisión** registrada hoy. Respuesta equivocada.
14. A las 21:15, otra pregunta («¿Cuántas revisiones hay registradas en total?»): lista la revisión de `AL-00906`, fraude confirmado, `12/4/2026 7:24:26 PM`.
15. A las 21:17, la pregunta P7 otra vez, sin cambios: **responde bien**. Una decisión, Javier Rivas Carreira, oficina Vigo Centro (OF-18), fraude confirmado, bloqueo pedido. El ciclo de la demo queda cerrado: consola, base de datos de la app, Lakehouse y agente.

*Fase 3 · El simulador, en directo*

16. Prueba en seco del simulador (`--destino consola`): 105 operaciones en un minuto. `azure-eventhub` 5.15.1 ya estaba instalado.
17. Copiar la cadena de conexión costó cuatro intentos. Dos veces el portapapeles tenía el comando recién copiado en lugar de la clave; y el botón de copiar de Fabric no copiaba, porque en las filas ocultas está desactivado hasta pulsar el ojo. Resuelto con un comando que espera en la terminal hasta que el portapapeles contiene una cadena que empieza por `Endpoint=sb://`: «Clave recibida: 221 caracteres».
18. Simulador en marcha a las 21:47, 30 minutos: 3.199 tarjetas activas, 294 comercios, 70 tarjetas de Ponte Alta. Unas 120 operaciones por minuto.
19. En el Eventstream, la vista previa del flujo muestra los eventos. El destino `transacciones` seguía sin configurar (*Node is not configured*).
20. Configurado el destino con el asistente **Get data**: tabla `transacciones` existente, formato JSON.
21. Comprobado en el Eventhouse a las 22:07: **415 operaciones** en tiempo real, **0 importes vacíos** y **1 segundo de retraso**. La primera fila es de las 22:03.

**Lo que aprendimos**
- *Con la capacidad recién reanudada, la consola lee antes de poder escribir.* La lectura del Lakehouse funcionaba y la primera escritura en la SQL database de la app falló con un error de red. Minutos después, sin cambiar nada, funcionó. No hemos comprobado la causa exacta; lo que sí sabemos es que conviene reanudar la capacidad con margen antes de una demo y abrir la consola un rato antes.
- *En Fabric, la app y sus elementos hijos comparten nombre.* Para abrir la consola hay que elegir el elemento padre. Si se abre un explorador de tablas, es la base de datos o su punto de conexión SQL.
- *En Fabric, el icono de copiar de una clave oculta no funciona hasta mostrarla con el ojo.* No da ningún aviso: simplemente no copia.
- *Copiar un comando borra la clave del portapapeles.* Parece obvio, pero falló dos veces. El orden seguro es pegar primero el comando, que espera, y copiar después la clave.
- *Una comprobación tiene que poder fallar.* La primera versión del comando buscaba el texto `EntityPath=` en lo copiado, y lo encontraba en el propio comando: dio por buena una cadena que no lo era. La definitiva exige que empiece por `Endpoint=sb://`.
- *El destino del Eventstream solo guarda desde que se configura.* El simulador llevaba dieciséis minutos enviando y esas operaciones no llegaron a la tabla. En la demo, primero el destino y después el simulador.
- *El asistente del destino respetó los tipos*: ningún importe vacío. El miedo era repetir lo de `edad` y `puntuacion_riesgo` de la fase 2.
- *El agente tarda unos minutos en ver los datos nuevos.* La misma pregunta dio «ninguna decisión» nueve minutos después del notebook 02 y la respuesta correcta a los catorce. En medio estaba la recarga del grafo. No hemos comprobado si el retraso es del grafo o del punto de conexión SQL del Lakehouse; el agente dijo estar consultando el Lakehouse. Para la demo: esperar unos cinco minutos y, si responde vacío, repetir.
- *El agente puede equivocarse con seguridad.* La respuesta vacía no avisaba de que los datos podían no estar al día. Antes de dar por buena una respuesta «no hay», conviene una pregunta de control sin filtros.
- *El agente da las fechas en formato de Estados Unidos y en UTC* (`12/4/2026 7:24:26 PM` para el 4 de diciembre a las 20:24). Si molesta en la demo, se puede pedir otro formato en las instrucciones del agente.
- *Añadir un Lakehouse a un notebook ya no lo convierte en el predeterminado.* Con los nombres de tabla cortos, Spark no sabe dónde buscar. Se arregla con una primera celda `%%configure -f` que fija `defaultLakehouse`. El notebook 02 del repositorio ya la lleva; queda por revisar si los notebooks 01 y 03 la necesitan al importarlos de nuevo.
- *El acceso directo funcionó a la primera.* La SQL database de la app aparece entre los orígenes de OneLake como «Consola de alertas», de tipo SQL database, y su tabla `RevisionAlertas` ya tenía la fila veinte minutos después de guardarla. El acceso directo trae las columnas de la app tal cual, con `revisada_en` en UTC.
- *Un archivo de cambios se aplica una sola vez.* Repetir `git am` con el mismo archivo da error y deja Git a medias; se sale con `git am --abort`, sin perder nada.
- *La consola no toca el Lakehouse.* Lee las alertas de `app_alertas` y guarda las decisiones en su propia tabla, `dbo.RevisionAlertas`. Una alerta deja de estar pendiente porque tiene una decisión en la consola, no porque cambie su estado en el Lakehouse.

**Probado**
- *Indicadores después de la decisión*: 52 pendientes, 13 de prioridad alta, 1 decidida hoy (1 con fraude confirmado) y 20.386,98 € en revisión. Cuadra: 20.559,89 € menos los 172,91 € de la operación de `AL-00906`. Los filtros pasan a 13 altas, 14 medias y 25 bajas.
- *Decididas en la consola*: una fila, 04 dic 2026 a las 20:24, `AL-00906`, Javier Rivas Carreira, fraude confirmado con bloqueo de tarjeta solicitado, el comentario y el usuario de la sesión como analista.

**Capturas**
- `assets/capturas/49-eventhouse-transacciones-en-directo.png`: las operaciones en tiempo real en el Eventhouse.
- `assets/capturas/48-eventstream-destino-inspeccionar.png` y `47-eventstream-destino-elegir-tabla.png`: el asistente del destino.
- `assets/capturas/46-eventstream-destino-sin-configurar.png`: el destino antes de configurarlo.
- `assets/capturas/45-eventstream-eventos-llegando.png`: la vista previa del flujo con los eventos.
- `assets/capturas/44-simulador-en-marcha.png`: la terminal con el simulador enviando.
- `assets/capturas/43-eventstream-claves-del-origen.png` y `42-eventstream-detalles-del-origen.png`: dónde está la cadena de conexión (claves ocultas; nombres del tema y de la clave tapados).
- `assets/capturas/100-agente-decision-de-la-consola.png`: el agente responde sobre la decisión de la consola.
- `assets/capturas/99-agente-total-de-revisiones.png`: el agente lista la revisión registrada.
- `assets/capturas/98-agente-sin-decisiones-todavia.png`: la primera respuesta, equivocada, antes de que los datos estuvieran disponibles.
- `assets/capturas/97-grafo-recarga-en-curso.png`: la recarga del grafo en curso.
- `assets/capturas/88-app-elementos-en-el-area-de-trabajo.png`: la app y sus elementos hijos en el panel de navegación (identificadores de los elementos de la ontología tapados).
- `assets/capturas/89-app-decision-formulario.png`: el formulario de decisión relleno.
- `assets/capturas/90-app-decision-error-de-red.png`: el error de red del primer intento.
- `assets/capturas/91-app-siguiente-alerta.png`: la siguiente alerta de la cola, con el formulario vacío.
- `assets/capturas/92-app-decision-registrada.png`: la consola tras guardar, con el aviso de decisión registrada (correo tapado).
- `assets/capturas/93-app-decididas-en-la-consola.png`: la pestaña **Decididas en la consola** (correo tapado en la cabecera y en la columna del analista).
- `assets/capturas/94-app-acceso-directo-revisionalertas.png`: el acceso directo `RevisionAlertas` en el Lakehouse, con la fila de la decisión (correo e identificador de la analista tapados).
- `assets/capturas/95-notebook-02-conectar-lakehouse.png`: el notebook 02 recién importado y el menú para conectarlo al Lakehouse.
- `assets/capturas/96-notebook-02-revisiones-copiadas.png`: el resultado del notebook 02, con la decisión ya en `revisiones` (nombre y correo tapados).

**Pendiente**
- [ ] Confirmar que la recarga del grafo terminó (aviso *Data load completed* con la hora del 4 de diciembre) y anotar el nombre exacto de la opción de **Load data**.
- [ ] Registrar en la consola las otras dos decisiones del guion (`AL-00912` y `AL-00928`) y repetir las preguntas P7 y P8.
- [ ] Revisar si los notebooks 01 y 03 necesitan la celda `%%configure` al importarlos de nuevo.
- [x] Hacer al agente la pregunta de tarjetas distintas (23 de 27). Hecho el 6 de diciembre.
- [ ] Llevar a la presentación las capturas del agente (diapositiva 30) y de la consola (31 y 32).
- [ ] Renombrar la variable `BRETEMA_LAKEHOUSE_ID`.
- [ ] Fase 3: anotar qué mapeo quedó en el destino (`transacciones_json` o `transacciones_mapping`).
- [x] Fase 3: probar `fn_rafagas(15m)` con una ráfaga anunciada. Hecho el 6 de diciembre.
- [ ] Fases 4 y 5, y la variante B de la ontología.

---

## 3 de diciembre de 2026 · Fases 6 y 7: relaciones, grafo, agente y Fabric App

**Hecho, en orden**

1. Devuelta `asignado_a_oficina` a Cliente → Oficina, con `oficina_id` en los dos lados.
2. Elegida la propiedad de unión en las otras diez relaciones.
3. Exportada la ontología y comprobada con `scripts/comprobar_ontologia.py`: nueve entidades con las propiedades de su tabla y doce relaciones con el origen y el destino correctos. «Todo coincide con el modelo».

4. Abierto **Manage graph** (**Configure Graph**): el grafo está sin materializar, las nueve entidades salen marcadas y aptas, y la vista previa dibuja los nueve nodos con sus relaciones.

5. En **Configure Graph**, las relaciones no tienen lista propia: aparecen al desplegar cada entidad con la flecha **>**. Las de Gestor (`trabaja_en` y `gestionado_por`) salen como **Ineligible** y **Not mapped**, sin poder marcarse, aunque sus propiedades de unión están elegidas y guardadas. El resumen (**Projection summary**) dibujaba los nueve nodos sin flechas. Pendiente de ver el motivo en el detalle de **Ineligible**.

6. Pulsado **Ineligible** en `trabaja_en`. El motivo: **No Datasource. This relationship does not have a configured data source.** A la relación le falta un origen de datos propio.
7. Decidido arreglarlo en lugar de seguir sin grafo. Solución en prueba: encender **Use mapping table?** en la ficha de la relación y elegir la tabla de la entidad de origen (`gestores` para `trabaja_en`). Se prueba primero con una relación y, si pasa a **Eligible**, se repite en las otras once.
8. Configurada `trabaja_en` con **Use mapping table** encendido: Gestor con `gestor_id`, tabla `gestores`, Oficina con `oficina_id`, y las columnas `gestor_id` y `oficina_id` en los dos **Match with**. Guardada.
9. Comprobado en **Configure Graph**: `trabaja_en` sale como **Eligible**, marcada, con origen «Gestor 2» y con la flecha en azul en la vista previa. `gestionado_por` sigue como **Ineligible**. La solución funciona; faltan las otras once.
10. Repetido en las otras once relaciones. Dos tropiezos: en `revisa` se eligió la tabla `alertas` y el desplegable **Match with** no ofrecía `revision_id` (la tabla correcta es `revisiones`); y `asignado_a_oficina` quedó como Cliente → Gestor, detectado con la exportación y `scripts/comprobar_ontologia.py`, y devuelto a Cliente → Oficina.
11. Comprobado en **Configure Graph**: primero once de doce (faltaba `gestionado_por`, la única flecha gris de la vista previa) y después las doce como **Eligible**, marcadas y con todas las flechas en azul. La exportación vuelve a dar «Todo coincide con el modelo». El grafo queda listo para materializar.
12. Pulsado **Continue**: el resumen (**Projection summary**) muestra los nueve nodos con todas sus flechas. La pantalla enseña abajo **Done** en gris y **Back** mientras el grafo se crea.
13. Creado el agente de datos **`AG_Bretema`** en el área de trabajo `Bretema`, con `Ontology_Bretema` como fuente y las instrucciones de `ontologia/README.md`.
14. Probadas las dos primeras preguntas del guion. La primera, correcta a la primera. La segunda acierta el comercio (Gasolineira Ponte Alta) y da la cifra en transacciones (32) en lugar de en tarjetas (23 de 27).
15. Confirmado el grafo: el elemento de grafo de la ontología muestra **Nodes (9)**, **Edges (12)** y *Data load completed at 03/12/2026, 18:01:16*. Tardó unos tres minutos desde el resumen (17:58).

**Fase 7, primeros pasos de la Fabric App**

16. En la carpeta `app`: Node.js v24.16.0 y `npm install` sin errores (690 paquetes; avisa de 12 vulnerabilidades en dependencias de la plantilla, sin tocar).
17. Creado `rayfin/.env` con los dos identificadores. Costó: primero se copió el del punto de conexión SQL, se cambió por el del Lakehouse creyendo que era el correcto (no lo era; ver el paso 26), y después el archivo quedó con las dos líneas vacías, con lo que cualquier comando de `rayfin` se paraba con «Environment variable 'BRETEMA_WORKSPACE_ID' … is not defined».
18. `npx rayfin login` correcto. `npx rayfin connector search` confirma `Bretema_LH` como tipo Lakehouse, con el mismo identificador de `.env`, `addEligible: true` y rol Admin.
19. `npx rayfin up --dry-run` correcto: área de trabajo `Bretema`, elemento «Consola de alertas», autenticación y datos, conector `bretema` y web.
20. `npx rayfin up`, primer intento: `404 Not Found`, la capacidad «is currently not available». Segundo y tercer intento, sin cambiar nada: ese error ya no sale y aparece otro, `403 Forbidden`, «Your tenant administrator requires your Fabric Apps to run embedded in the Fabric portal».
21. Cambiado `app/rayfin/rayfin.yml` a `embedded.only: true`. El 403 desaparece.
22. Cuarto intento: `Package exports entry not found: …/packages/data/dist/index.js`. `npm run -w @rayfin-app/data build` (`tsc -b`) no generaba nada: quedaba una caché de compilación sin la carpeta `dist`. Resuelto con `npx tsc -b packages/data --force`.
23. Quinto intento: la app se despliega (`runtime`, `data` y `staticHosting` en *success*), pero el conector `bretema` queda en *warning*: `400 Bad Request`, «Source attachment failed». Rayfin pregunta antes si reutiliza el elemento «Consola de alertas» creado en el primer intento; se acepta.
24. Para investigarlo: `connector inspect --name bretema` da un 400 propio (no sustituye las variables de `rayfin.yml`, visto en el código de la CLI) y la prueba directa da `CapacityNotActive`: la capacidad estaba pausada. Reanudada en Azure, `connector inspect --workspace "Bretema" --item "Bretema_LH" --type fabric-sqlanalytics` lista las tablas, con `dbo.app_alertas` y `dbo.app_movimientos`.
25. Con la capacidad activa, el conector sigue fallando igual. Tampoco lo arregla escribir los identificadores directamente en `rayfin.yml` en lugar de las variables.
26. La causa: el conector llevaba el identificador del Lakehouse y necesita el del **punto de conexión SQL de análisis**. Cambiado en local y desplegado de nuevo: **`connectors: success`**. La app queda desplegada entera a las 19:22.
27. Abierta la consola desde el área de trabajo (el elemento de tipo **App**; hay otros con el mismo nombre, que son su SQL database y el punto de conexión SQL). Carga dentro del portal sin pedir inicio de sesión y muestra las 53 alertas abiertas con su detalle y los movimientos de la tarjeta.

**Lo que aprendimos**
- *El conector del Lakehouse quiere el identificador del punto de conexión SQL, no el del Lakehouse.* `rayfin connector search` devuelve el del Lakehouse, y con él Fabric responde «Source attachment failed» sin más explicación. La pista estaba en el README de otra Fabric App publicada en GitHub. Es el tropiezo más caro de la tarde: tres despliegues y dos hipótesis descartadas (la capacidad y las variables).
- *Con la capacidad pausada, todo falla con mensajes distintos*: «capacity … is currently not available» o `CapacityNotActive`. Antes de investigar un error de Fabric, mirar en Azure que la capacidad está **Active**.
- *`tsc -b` puede no compilar nada* si queda una caché (`.tsbuildinfo`) sin la carpeta `dist`. Con `--force` compila siempre.
- *`connector inspect --name` no sirve con variables en `rayfin.yml`*; hay que usar la forma con `--workspace` e `--item`.
- *El inquilino, por defecto, solo admite Fabric Apps dentro del portal.* La plantilla venía con `embedded.only: false` y Fabric la rechaza con un 403. El propio mensaje dice el arreglo.
- *El error de capacidad «not available» fue pasajero.* Antes de buscar causas, repetir el comando.
- *La dirección del Lakehouse cambia según la vista.* En la vista **Lakehouse** lleva `/lakehouses/` y en la vista SQL, `/sqlanalyticsendpoints/` con otro identificador. Para el conector vale el segundo.
- *VS Code no encuentra con Cmd+P los archivos que Git ignora*, como `rayfin/.env`.
- *La ontología trae compañía.* En el área de trabajo aparecen dos elementos que nadie creó a mano: el grafo (`Ontology_Bretema_graph_…`) y un Eventhouse (`Ontology_Bretema_eh_…`) con su base de datos KQL, vacío (0 B) y ligado a la ontología y al Lakehouse. La documentación no explica para qué sirve el Eventhouse. No se toca. En la formación preguntarán por él.
- *El agente responde sobre la ontología aunque el explorador diga «No tables selected yet».* Ese aviso está pensado para lakehouses y almacenes.
- *El agente elige qué contar.* A «¿en qué comercio coincidieron más?» respondió con operaciones, no con tarjetas. El dato es correcto, pero para el «23 de 27» hay que pedir tarjetas distintas. Añadida la pregunta de repuesto al guion.
- *Una relación puede estar bien configurada para la ontología y no servir para el grafo.* Con **Use mapping table?** apagado basta elegir una propiedad en cada lado, pero el grafo exige que la relación tenga su propio origen de datos. En la vista previa de **Configure Graph** las flechas se dibujan igual, así que solo se ve al desplegar cada entidad.
- *El grafo es opcional.* La documentación de Microsoft dice que la ontología funciona sin él y que el agente de la ontología solo lo usa cuando mejora la respuesta. Si las relaciones no llegan a ser aptas, se puede seguir con el agente sin materializarlo.
- *El estado **Eligible** de Configure Graph es la comprobación que faltaba*: una entidad solo es apta si tiene tabla enlazada y clave. Las nueve lo son.
- *Con la tabla de mapeo, la propiedad del origen pasa a ser su clave.* Antes las dos fichas tenían la propiedad de unión (`oficina_id` en Gestor y en Oficina). Ahora cada lado lleva su clave y la tabla del centro dice qué gestor va con qué oficina.
- *La vista previa de Configure Graph sirve de lista de comprobación*: flecha azul, relación apta y marcada; flecha gris, relación que no entra en el grafo.
- *Cada relación aparece dos veces en la lista*, bajo su entidad de origen y bajo la de destino. Su columna **Source** muestra el origen de datos de la tabla de mapeo, así que también sirve para ver si la tabla es la correcta.
- *Si **Match with** no ofrece la columna que buscas, la tabla de mapeo está mal elegida.*
- *En la columna **Source**, cada entidad aparece con su nombre y un «2»* (Oficina 2, Gestor 2…). No sabemos todavía qué indica; no afecta al estado. La relación ya apta muestra el de su entidad de origen (`trabaja_en`: Gestor 2).
- *Los archivos de cambios se colaron dentro de la carpeta del repositorio* y `git status` los listaba como archivos sin seguimiento. Añadido `*.patch` a `.gitignore`.

**Capturas**
- `assets/capturas/87-app-consola-de-alertas.png`: la consola dentro de Fabric, con el correo de la sesión tapado.
- `assets/capturas/86-app-base-de-datos.png`: la SQL database de la app, con `RevisionAlertas`.
- `assets/capturas/85-ontologia-eventhouse-automatico.png`: el Eventhouse que Fabric crea junto a la ontología, con el identificador tapado.
- `assets/capturas/84-grafo-materializado.png`: el grafo cargado, con nueve nodos y doce aristas.
- `assets/capturas/83-agente-pregunta-ponte-alta.png`: el agente encuentra la Gasolineira Ponte Alta.
- `assets/capturas/82-agente-pregunta-alertas-abiertas.png`: 53 alertas abiertas y las oficinas con más.
- `assets/capturas/81-agente-instrucciones.png`: `AG_Bretema` con la ontología como fuente y las instrucciones.
- `assets/capturas/80-ontologia-grafo-resumen-proyeccion.png`: **Projection summary** con las doce relaciones.
- `assets/capturas/79-ontologia-grafo-doce-relaciones-aptas.png`: **Configure Graph** con las doce relaciones aptas y todas las flechas en azul.
- `assets/capturas/78-ontologia-grafo-once-de-doce.png`: once relaciones aptas y `gestionado_por` pendiente, con su flecha en gris.
- `assets/capturas/77-ontologia-grafo-relacion-apta.png`: **Configure Graph** con `trabaja_en` ya apta y marcada.
- `assets/capturas/76-ontologia-relacion-tabla-de-mapeo.png`: la ficha de `trabaja_en` con **Use mapping table** encendido y la tabla `gestores`.
- `assets/capturas/75-ontologia-relacion-sin-origen-de-datos.png`: el aviso **No Datasource** que sale al pulsar **Ineligible** en `trabaja_en`.
- `assets/capturas/74-ontologia-grafo-relaciones-no-aptas.png`: Gestor desplegado en **Configure Graph**, con sus dos relaciones como **Ineligible** y **Not mapped**.
- `assets/capturas/73-ontologia-configurar-grafo.png`: la pantalla **Configure Graph** antes de materializar. En `ontologia/README.md` y en la guía de la fase 6.

**Probado**
- *La consola desplegada* muestra 53 alertas pendientes, 14 de prioridad alta y 20.559,89 € en revisión; los filtros dan 14 altas, 14 medias y 25 bajas, y la primera de la cola es `AL-00906` con 97 puntos. Todo coincide con los CSV.
- *Pregunta 1 del agente*, en 27 segundos: 53 alertas abiertas; Vigo Centro 12, Vigo Bouzas 5, Ourense Centro 4, y cinco oficinas con 3 (Cangas, A Coruña Matogrande, Ourense O Couto, Tui y A Coruña Cantón). Coincide con los CSV.
- *Pregunta 2 del agente*, en 32 segundos: Gasolineira Ponte Alta (CO-0188), 32 transacciones. Comprobado sobre los CSV: de las 27 tarjetas con fraude confirmado desde el 15 de octubre, 23 pasaron por Ponte Alta en los 60 días anteriores y sumaron 32 operaciones. Los siguientes comercios, CO-0185 y CO-0187, coinciden con 11 tarjetas y 14 operaciones cada uno.
- La exportación del 3 de diciembre, guardada en `ontologia/exportada/Ontology_Bretema.rdf`, pasa el comprobador sin diferencias. El archivo no incluye las propiedades de unión, las claves ni los enlaces con las tablas: eso lo validará el grafo.

**Pendiente**
- [ ] Hacer al agente la pregunta de tarjetas distintas (23 de 27) y el resto de las preguntas del guion.
- [ ] Llevar la captura de la respuesta a la diapositiva 30.
- [ ] Fase 7: registrar una decisión en la consola y capturar la pestaña «Decididas en la consola».
- [ ] Llevar la captura de la consola a la diapositiva 31.
- [ ] Fase 7: acceso directo a `RevisionAlertas` en el Lakehouse y notebook 02.
- [ ] Renombrar la variable `BRETEMA_LAKEHOUSE_ID` a un nombre que no confunda (por ejemplo `BRETEMA_SQL_ENDPOINT_ID`), en `rayfin.yml`, `.env.example` y la guía.
- [ ] Aclarar qué pausa la capacidad: se encontró pausada a las 19:15 en mitad de las pruebas.
- [ ] Revisar las 12 vulnerabilidades que señala `npm install` en las dependencias de la plantilla.
- [ ] Captura del lienzo y de la ficha de Alerta con las relaciones corregidas.

## 30 de noviembre de 2026 · Fase 6: la ontología

**Hecho, en orden**

1. Comprobado en el portal de administración que el ajuste **Users can create Ontology (preview) items** está activado para toda la organización.
2. Creada la ontología **`Ontology_Bretema`** en el área de trabajo `Bretema`. Es la variante A, con todo enlazado al Lakehouse. La guía y el resto del repositorio usan ya ese nombre (antes `BancoBretemaFraude`); la variante B se llamará `Ontology_Bretema_RT`.

3. Importado `ontologia/banco_bretema.ttl` con **Import ontology**: **9 tipos de entidad y 12 tipos de relación**, a la primera. El lienzo los dibuja en la vista **Full ontology**.
4. Presentación actualizada (ver más abajo).
5. Enlazada la primera entidad, **Oficina**, con la tabla `oficinas` de `Bretema_LH`: **Bind data › OneLake catalog**. Fabric propuso las siete columnas como propiedades, con su nombre y su tipo, sin tocar nada. Falta definir la clave.
6. Comprobada la pestaña **Instances** de Oficina: aparecen las 24 oficinas, con sus siete propiedades.
7. Enlazadas las otras ocho entidades con sus tablas de `Bretema_LH`. Comprobada la ficha de **Revision**: clave `revision_id` y siete propiedades enlazadas a `revisiones`. Las demás se comprobarán al configurar las relaciones.
8. Abierta la ficha de la primera relación, `trabaja_en` (Gestor → Oficina): origen y destino vienen de la importación; falta elegir la propiedad de cada lado.
9. Configurada y guardada `trabaja_en`: `oficina_id` en Gestor y en Oficina. Al intentar seguir con las demás se cambiaron el origen y el destino dentro de la misma ficha, y `trabaja_en` quedó uniendo Revision con Alerta; devuelta a Gestor y Oficina y comprobado en el lienzo. Las otras once siguen sin configurar.
10. Exportada la ontología (**Export**, archivo `.rdf`) y comprobada con `scripts/comprobar_ontologia.py`: las nueve entidades tienen el número de propiedades de su tabla y once relaciones tienen bien el origen y el destino. `asignado_a_oficina` había quedado como Revision → Alerta: hay que devolverla a Cliente → Oficina.

**Decisiones**
- *La ontología va antes que el directo.* La fase 3 se queda a medias (Eventstream publicado, sin simulador): la variante A de la ontología y el agente solo necesitan el Lakehouse, que está hecho desde el día 26.

**Lo que aprendimos**
- *El portal sí ofrece **Import ontology*** en la pantalla inicial de una ontología vacía, junto a **Start with Ontology agent**. La documentación que encontramos hoy solo describía generar la ontología desde un modelo semántico o construirla a mano.
- *Lo hecho tiene que verse desde la portada.* Las capturas de la ontología estaban en el repositorio, pero repartidas entre `ontologia/README.md` y la carpeta de capturas, y la portada no lo reflejaba. Ahora la portada enseña lo último con imágenes y la guía de la fase 6 recorre lo hecho pantalla a pantalla.
- *Cambiar el origen o el destino en la ficha de una relación no abre otra relación: modifica esa.* Cada relación tiene su ficha y se llega a ella desde el explorador. La comprobación antes de tocar nada: que **Relationship name** sea la que se quiere configurar. La tabla de la guía, con «origen → destino», se podía leer como valores que había que poner; ahora lo avisa.
- ***Export** descarga la ontología en RDF/XML* y se puede comprobar con un script. Incluye entidades, propiedades con su tipo, relaciones con origen y destino, descripciones y sinónimos. No incluye los enlaces con las tablas, las claves ni las propiedades de unión de las relaciones.
- *Dos relaciones entre el mismo par de entidades se dibujan como una sola flecha con «+1»*: fue la pista de que `asignado_a_oficina` estaba mal.
- ***Save** en gris no significa error*: no hay cambios pendientes.
- *Las relaciones se configuran en su ficha*, que se abre con **View Relationship Type details**; el botón solo aparece con una relación seleccionada. La descripción que venía en el Turtle indica qué propiedades unir.
- *El lienzo no dice si una entidad está enlazada.* Para comprobarlo hay que abrir su ficha (**View Entity Type details**) y mirar la clave, las propiedades y el origen.
- *El catálogo de OneLake lista diez tablas y esconde el resto* tras **Show more Tables**. `transacciones`, la undécima por orden alfabético, parecía no existir.
- *Bind data propone solo una propiedad por columna*, con el nombre y el tipo de la tabla Delta. Con los nombres de columna bien puestos en el Lakehouse no hay nada que corregir.
- *La clave no se elige al enlazar.* Se define después, en la ficha de la entidad, con **Define entity type key**.
- *El resumen de la importación del Turtle no apareció* (o no se llegó a ver): la ontología se abrió directamente con las 9 entidades y las 12 relaciones.
- *Es la «experiencia nueva» de Ontology*: lo avisa una banda en la parte superior. Tiene espacios de nombres (**Namespace**), historial de versiones (**Version history**) y exportación (**Export**).

**Capturas**
- `assets/capturas/02-ajuste-ontologia-activado.png`: el ajuste del inquilino activado. En la [fase 0](paso-a-paso/00-preparacion.md).
- `assets/capturas/60-ontologia-vacia.png`: la ontología recién creada, vacía. En la [fase 6](paso-a-paso/06-ontologia.md) y en [ontologia/README.md](../ontologia/README.md).
- `assets/capturas/61-ontologia-importada.png`: el lienzo con las entidades y las relaciones tras importar el Turtle. En la fase 6, en `ontologia/README.md` y en la diapositiva 26.
- `assets/capturas/71` y `72`: la relación `trabaja_en` configurada y el lienzo después. En `ontologia/README.md` y en la guía de la fase 6.
- `assets/capturas/69` y `70`: la relación `trabaja_en` seleccionada en el explorador y su ficha, antes de configurarla. En `ontologia/README.md`.
- `assets/capturas/68-ontologia-revision-con-clave.png`: la ficha de Revision con la clave definida. En `ontologia/README.md`.
- `assets/capturas/67-ontologia-catalogo-tablas.png`: el catálogo de OneLake con diez tablas y el enlace **Show more Tables**. En `ontologia/README.md`.
- `assets/capturas/66-ontologia-instancias-oficina.png`: la pestaña **Instances** de Oficina, con las oficinas leídas del Lakehouse. En `ontologia/README.md`.
- `assets/capturas/62` a `65`: el enlace de Oficina pantalla a pantalla: inicio de **Bind data**, la tabla como origen principal, las propiedades propuestas y la ficha de la entidad. En `ontologia/README.md`; la 65 está en la diapositiva 27 y un recorte de la 64, en la 28.

**Presentación**
- Dos diapositivas nuevas: la 26, «La ontología, ya en Fabric», con la captura del lienzo, y la 27, «Una entidad por dentro: Oficina», con la ficha de la entidad. La presentación pasa a 38 diapositivas y las siguientes se desplazan dos puestos.
- La diapositiva 28, «Cada entidad, enlazada a su tabla», lleva ya una captura real en lugar del hueco pendiente.
- Nombres reales en todas las diapositivas: `Bretema_LH`, `Bretema_EH`, `Bretema_ES` y `Ontology_Bretema`. Siguen con el nombre de la guía los elementos que aún no existen: `AG_Bretema`, `KQL_Fraude` y `ACT_Rafagas`.
- Notas de la diapositiva 22: 23 de 27 y 93 tarjetas, confirmadas en el Eventhouse.
- Huecos de captura pendiente: 17, 23, 24 y 30.

**Pendiente**
- [ ] Definir la clave de Oficina y enlazar las otras ocho entidades con sus tablas de `Bretema_LH`, cada una con su clave.
- [ ] Configurar las doce relaciones, crear el grafo y el agente de datos.
- [ ] Llevar a la presentación las capturas del Lakehouse, del Eventhouse y del gráfico de anomalías.

## 26 de noviembre de 2026 · Fases 0, 1 y 2: capacidad, Lakehouse y Eventhouse, terminadas

**Hecho, en orden**

*Fase 0 · Preparación*
1. Localizada la suscripción de Azure de las demos y su capacidad de Fabric: **F2**, región **Spain Central**, estado activo.
2. Comprobado en **Portal de administración › Capacity settings › Fabric Capacity** que la capacidad aparece y que la cuenta es administradora del inquilino (se ve **Tenant settings**).
3. Creada el área de trabajo **`Bretema`** sobre la F2, con el logo del banco.

*Fase 1 · Lakehouse*

4. Creado el Lakehouse **`Bretema_LH`**, con esquemas. Fabric crea con él su punto de conexión de análisis SQL.
5. Subidos los ocho CSV de `datos/` a `Files/`.
6. Importado el notebook `01_cargar_lakehouse` desde la página del área de trabajo (**Import › Notebook**) y conectado a `Bretema_LH` como Lakehouse predeterminado.
7. Ejecutado el notebook con `ORIGEN = "files"` y `CARPETA = "Files"`: terminó sin errores y sin tocar el código. Es la primera ejecución real con Delta.
8. Comprobado: once tablas en **Tables › dbo** (las ocho del banco, `app_alertas`, `app_movimientos` y `revisiones`) y las cinco comprobaciones en `OK`. Sesión de Spark parada. **Fase 1 terminada.**

*Fase 2 · Eventhouse*

9. Creado el Eventhouse **`Bretema_EH`**, con su base de datos KQL del mismo nombre, en Spain Central.
10. Abierto el conjunto de consultas que Fabric crea con la base de datos, `Bretema_EH_queryset`, y pegado `kql/01_tablas.kql` (copiado con `pbcopy`).
11. Creadas las seis tablas, ejecutando los comandos `.create-merge table` uno a uno: `alertas` y `transacciones` en la carpeta **Banco**; `clientes`, `comercios`, `oficinas` y `tarjetas` en **Referencia**. Es la primera vez que el script se ejecuta en un Eventhouse real.
12. Creado el mapeo JSON `transacciones_json`, después de corregir el comando (ver «Lo que aprendimos»).
13. Cargado `oficinas.csv` con **Get data › Local file** (pasos Source, Configure, Inspect y Summary): «Successfully ingested». Comprobado con una consulta: 24 filas y 0 cabeceras.
14. Cargado `comercios.csv`, revisando antes la pantalla **Inspect**: 294 filas, las del CSV.
15. Cargados `tarjetas.csv`, `clientes.csv`, `alertas.csv` y `transacciones.csv` con el mismo asistente.
16. Primera comprobación de filas: `comercios` y `oficinas` tenían el doble (cargadas dos veces) y, más tarde, `comercios` el triple. `oficinas` se vació con `.clear table oficinas data` y se recargó una vez.
17. Comprobación de tipos: las dos columnas `int`, `clientes.edad` y `alertas.puntuacion_riesgo`, estaban vacías. El asistente había creado `edad_1` y `puntuacion_riesgo_1`, de tipo `long`, y había cargado ahí los valores.
18. Arreglo sin recargar: `.drop column` de la columna vacía y `.rename column` de la que tenía los datos, en las dos tablas; y `.set-or-replace comercios <| comercios | distinct *` para quitar las filas repetidas.
19. Comprobación final, a las 16:22: las seis tablas con sus filas (949, 2.400, 294, 24, 3.236 y 161.462) y todas las columnas de número y de fecha con valor. **Carga del Eventhouse terminada.**
20. Creada la tabla `perfil_tarjetas` con `.set-or-replace`: 3.236 filas, una por tarjeta, en menos de un segundo. Aparece la carpeta **Fraude**.
21. Creadas las cinco funciones de `kql/02_funciones.kql`, a la primera y sin errores: `fn_transacciones`, `fn_rafagas`, `fn_alertas_tiempo_real`, `fn_punto_compromiso` y `fn_tarjetas_expuestas`, en **Functions › Fraude**. Es la primera vez que el script se ejecuta en un Eventhouse real.
22. Primera consulta de la demo, C2 (`fn_punto_compromiso`): **Gasolineira Ponte Alta, 23 de 27 tarjetas, 85,2 %**; los comercios siguientes, 11 (40,7 %). Coincide con lo calculado sobre los CSV. En 0,3 segundos.
23. C3 (`fn_tarjetas_expuestas`): **93 tarjetas** pasaron por Ponte Alta del 3 al 11 de octubre; 70 activas y 23 bloqueadas.
24. C5, el gráfico de anomalías: las compras diarias en comercios de riesgo alto, estables hasta mediados de octubre y disparadas después, con el pico de 17 del 7 de noviembre marcado como anomalía. **Fase 2 terminada.**

*Fase 3 · Eventstream y simulador*

25. Creado el Eventstream **`Bretema_ES`** con un origen **Custom endpoint**. La guía y el resto del repositorio usan ya ese nombre (antes `ES_Transacciones`).
26. Añadido el destino Eventhouse `transacciones` en modo **Direct ingestion** y publicado el Eventstream (modo **Live**). El destino queda con aviso hasta configurar la tabla.

Los nombres reales sustituyen a los de la guía en todo el repositorio: `Bretema` (área de trabajo), `Bretema_LH` (antes `LH_Bretema`) y `Bretema_EH` (antes `EH_Bretema`).

**Notebooks**
- Nuevo `notebooks/01_crear_tablas_sql.ipynb`: crea las mismas tablas que `01_cargar_lakehouse`, pero con `CREATE TABLE` e `INSERT … SELECT` en Spark SQL, una sentencia por celda. Lee los CSV de `Files/`.

**Probado**
- `01_crear_tablas_sql` en local con Spark 3.5: las 32 sentencias se ejecutan y las 13 comprobaciones salen en `OK`. En local las tablas se guardaron en Parquet, porque no hay Delta instalado; falta ejecutarlo en Fabric.

- `01_cargar_lakehouse` **en Fabric (F2)**: las cinco comprobaciones salen en `OK` con las cifras esperadas: 53 alertas abiertas, 37 tarjetas bloqueadas por fraude, 949 alertas en `app_alertas`, 161.462 transacciones y 93 tarjetas en Ponte Alta del 3 al 11 de octubre. La consulta final devuelve Vigo Centro 12, Vigo Bouzas 5, Ourense Centro 4, Tui 3 y A Coruña Cantón 3. Son las mismas cifras que da `scripts/comprobar_historia.py` sobre los CSV: esas cinco quedan confirmadas en Fabric. Las demás de la presentación (por ejemplo, 23 de 27 tarjetas en Ponte Alta) se confirmarán en el Eventhouse. La celda de comprobaciones tardó unos 3 segundos y la consulta final 2. Entre la primera celda (14:02:07) y la última (14:03:34) pasó cerca de minuto y medio; el arranque de la sesión no está medido.

- Carga de `oficinas.csv` **en el Eventhouse**: la consulta de comprobación devuelve 24 filas y 0 cabeceras, en 0,05 s. El asistente respetó los tipos de la tabla creada antes y no cargó el encabezado como dato.

- Carga de `comercios.csv` **en el Eventhouse**: la página de la tabla muestra 294 filas, las mismas que el CSV, y la vista previa con las tildes correctas.

- Carga completa del Eventhouse, comprobada con las dos consultas de `kql/01_tablas.kql`: filas y valores coinciden con los CSV en las seis tablas.

**Capturas**
- `assets/capturas/00-area-de-trabajo-fabric.png`: el área de trabajo recién creada, vacía y con el rombo de capacidad. Está en la [fase 0](paso-a-paso/00-preparacion.md) y en la diapositiva 19 de la presentación.
- `assets/capturas/10-lakehouse-csv-subidos.png`: el Lakehouse con los ocho CSV subidos. En la [fase 1](paso-a-paso/01-lakehouse.md); todavía no está en la presentación.
- `assets/capturas/11-lakehouse-y-punto-sql.png`: la lista del área de trabajo con el notebook importado, el Lakehouse y el punto de conexión SQL que Fabric crea con él (recorte). En la [fase 1](paso-a-paso/01-lakehouse.md); todavía no está en la presentación.
- `assets/capturas/12-notebook-con-lakehouse.png`: el notebook `01_cargar_lakehouse` abierto en Fabric, con `Bretema_LH` como Lakehouse predeterminado y la celda de parámetros con los valores por defecto. En la [fase 1](paso-a-paso/01-lakehouse.md); todavía no está en la presentación.
- `assets/capturas/13-notebook-comprobaciones-ok.png`: el final del notebook `01_cargar_lakehouse` ejecutado en Fabric, con las cinco comprobaciones en `OK` y las oficinas con más alertas abiertas. Recortada para dejar fuera las pestañas del navegador. En la [fase 1](paso-a-paso/01-lakehouse.md); todavía no está en la presentación.
- `assets/capturas/14-lakehouse-once-tablas.png`: el explorador del notebook con las once tablas de `Bretema_LH` en **Tables › dbo** y la celda de parámetros tal como se ejecutó. Recortada para dejar fuera las pestañas del navegador. En la [fase 1](paso-a-paso/01-lakehouse.md); todavía no está en la presentación.
- `assets/capturas/21-eventhouse-queryset-vacio.png`: el conjunto de consultas `Bretema_EH_queryset` abierto y vacío, antes de crear las tablas. Recortada para dejar fuera las pestañas del navegador. En la [fase 2](paso-a-paso/02-eventhouse.md); todavía no está en la presentación.
- `assets/capturas/22-eventhouse-mapeo-json.png`: el mapeo JSON creado, con el comando corregido en una pestaña nueva del conjunto de consultas. Recortada y con el identificador de la base de datos tapado. En la [fase 2](paso-a-paso/02-eventhouse.md); todavía no está en la presentación.
- `assets/capturas/23-eventhouse-seis-tablas.png`: el panel del Eventhouse con las carpetas **Banco** y **Referencia** desplegadas y las seis tablas. En la [fase 2](paso-a-paso/02-eventhouse.md); todavía no está en la presentación.
- `assets/capturas/24-eventhouse-carga-oficinas.png`: el resumen del asistente **Get data** tras cargar `oficinas.csv`. En la [fase 2](paso-a-paso/02-eventhouse.md); todavía no está en la presentación.
- `assets/capturas/25-eventhouse-comprobacion-oficinas.png`: la consulta de comprobación sobre `oficinas`, con 24 filas y 0 cabeceras; en el panel, las seis tablas. En la [fase 2](paso-a-paso/02-eventhouse.md); todavía no está en la presentación.
- `assets/capturas/26-eventhouse-inspect-comercios.png`: la pantalla **Inspect** del asistente con `comercios.csv`: formato CSV, **First row header** activado y la vista previa. En la [fase 2](paso-a-paso/02-eventhouse.md); todavía no está en la presentación.
- `assets/capturas/27-eventhouse-tabla-comercios.png`: la página de la tabla `comercios` con 294 filas, la vista previa y el panel de detalles. Con la cuenta de usuario tapada. En la [fase 2](paso-a-paso/02-eventhouse.md); todavía no está en la presentación.
- `assets/capturas/28-eventhouse-columnas-int-vacias.png`: la comprobación de tipos tras la primera carga, con las dos columnas `int` a 0 y `comercios` triplicada.
- `assets/capturas/29-eventhouse-mapeo-edad_1.png`: el mapeo del asistente para `clientes`, con la posición 4 del CSV dirigida a `edad_1`.
- `assets/capturas/30-eventhouse-columnas-corregidas.png`: el esquema después del arreglo, con `edad` y `puntuacion_riesgo` como `long`.
- `assets/capturas/31-eventhouse-comprobacion-final.png`: la comprobación de tipos con las seis tablas correctas. Las cuatro están en la [fase 2](paso-a-paso/02-eventhouse.md#4-comprobar-la-carga); todavía no están en la presentación.
- `assets/capturas/32-eventhouse-perfil-tarjetas.png`: la tabla `perfil_tarjetas` recién creada, con 3.236 filas. En la [fase 2](paso-a-paso/02-eventhouse.md#5-preparar-la-detección); todavía no está en la presentación.
- `assets/capturas/33-eventhouse-funciones.png`: el panel con las cinco funciones en **Functions › Fraude**. En la [fase 2](paso-a-paso/02-eventhouse.md#5-preparar-la-detección); todavía no está en la presentación.
- `assets/capturas/34-eventhouse-punto-compromiso.png`: el resultado de C2, con Ponte Alta en cabeza. En la [fase 2](paso-a-paso/02-eventhouse.md#6-primeras-consultas-sobre-el-histórico); es la captura prevista para la diapositiva 22.
- `assets/capturas/35-eventhouse-tarjetas-expuestas.png`: el resultado de C3, 93 tarjetas expuestas.
- `assets/capturas/36-eventhouse-grafico-anomalias.png`: el gráfico de anomalías de C5. Las dos están en la [fase 2](paso-a-paso/02-eventhouse.md#6-primeras-consultas-sobre-el-histórico); la 36 es la otra captura que la presentación tenía reservada.
- `assets/capturas/40-eventstream-origen.png`: el lienzo del Eventstream con el origen y el flujo, en modo edición. En la [fase 3](paso-a-paso/03-eventstream-simulador.md); todavía no está en la presentación.
- `assets/capturas/41-eventstream-publicado.png`: el Eventstream publicado, con origen, flujo y destino. En la [fase 3](paso-a-paso/03-eventstream-simulador.md); todavía no está en la presentación.
- `assets/capturas/20-eventhouse-creado.png`: el Eventhouse `Bretema_EH` recién creado, vacío, con su base de datos KQL. En la [fase 2](paso-a-paso/02-eventhouse.md); todavía no está en la presentación.
- `assets/capturas/00-capacidad-f2-azure.png`: la capacidad F2 en el portal de Azure, activa y en Spain Central. Está recortada y con el identificador de la suscripción tapado. En la [fase 0](paso-a-paso/00-preparacion.md); todavía no está en la presentación.

**Presentación**
- Diapositiva nueva, la 19: «Fase 0: el área de trabajo sobre la F2». La presentación pasa a 36 diapositivas y las siguientes se desplazan un puesto.

**Lo que aprendimos**
- *Dos cuentas, dos papeles.* La suscripción de Azure cuelga de una cuenta personal, pero Fabric no admite cuentas personales: se entra con una cuenta profesional del directorio de esa suscripción. Conviene tener apuntadas las dos (fuera del repositorio, que es público).
- *La opción «Fabric» salía en gris al crear el área de trabajo*, aunque la capacidad estaba activa en Azure y los permisos ya eran correctos en el portal de administración. **Se resolvió recargando la página de Fabric**: el panel se había abierto antes de que Fabric reconociera la capacidad. Qué comprobar si recargar no basta: [fase 0](paso-a-paso/00-preparacion.md#si-la-opción-fabric-sale-en-gris).
- *Los ajustes del inquilino pueden tardar hasta una hora*, no unos minutos como decía la guía. Corregido.
- *Un repositorio dentro de OneDrive y `git am` con varios cambios seguidos no se llevan bien.* Al aplicar doce parches de una vez, git se paró dos veces con «does not match index», cada vez en un paso distinto: los archivos que acababa de escribir un parche figuraban como cambiados al aplicar el siguiente. Pausar OneDrive no lo evitó. Se resolvió juntando todo en **un único parche**, que entró a la primera. Desde ahora cada actualización llega como un solo archivo `.patch`. Si vuelve a pasar: `git am --abort` deja el repositorio como estaba.

- *Fabric crea un conjunto de consultas con cada base de datos KQL*: `Bretema_EH_queryset`, colgando de la base de datos en el panel del Eventhouse. No hace falta crear uno para la fase 2; la guía indica ya ese camino. La fase 4 habla todavía de crear `KQL_Fraude`: falta decidir si se usa el que crea Fabric.
- *En el conjunto de consultas, **Run** ejecuta lo que esté seleccionado.* Con todo el archivo seleccionado intentó ejecutar las 125 líneas como una sola consulta y devolvió «Syntax error: A recognition error occurred». Los comandos que empiezan por punto van de uno en uno: un clic dentro del comando, sin seleccionar, y **Run**.
- *La consulta de comprobación ejecutada antes de tiempo* da «Failed to resolve table expression named 'tarjetas'»: avisa de que falta una tabla y no cambia nada.
- *El mapeo JSON del script estaba mal.* Con `"path"` y `"datatype"` junto a `"column"`, Fabric devolvió `BadRequest_InvalidMapping`. Corregido en `kql/01_tablas.kql`: la ruta va dentro de `"Properties": {"Path": …}`, como en la documentación actual. Con ese formato se creó a la primera (0,2 s).
- *Para copiar un script del repositorio sin abrirlo*: `pbcopy < kql/01_tablas.kql` desde la terminal, o el botón **Copy raw file** del archivo en GitHub.

- *El asistente **Get data** añade, no sustituye.* Cargar dos veces el mismo CSV deja la tabla con el doble de filas y no avisa. Una carga por tabla, y la comprobación de filas al terminar.
- *El asistente lee los enteros de un CSV como `long`.* Si la columna de la tabla es `int`, no da error: crea otra columna con el sufijo `_1`, carga ahí los valores y deja la original vacía. Las filas cuadran, así que solo se ve si se cuentan los valores de cada columna. Se descubre con `.show table … ingestion csv mappings`, que enseña a qué columna va cada posición del archivo. Corregido en `kql/01_tablas.kql`: `edad` y `puntuacion_riesgo` son ahora `long`.
- *Contar filas no basta para dar una carga por buena.* El script tiene ahora dos comprobaciones: filas por tabla y valores por columna de número o de fecha.
- *Se puede arreglar sin recargar*: `.drop column`, `.rename column` y `.set-or-replace … | distinct *` funcionaron a la primera en el Eventhouse.
- *En KQL, mejor `long` que `int` en todas partes.* Al revisar `kql/02_funciones.kql` antes de ejecutarlo apareció el mismo riesgo: `fn_alertas_tiempo_real` une dos ramas con la columna `puntuacion_riesgo`, una `long` y otra `int`, y `union` las habría separado en dos columnas. Corregido antes de ejecutarlo: `tolong` en lugar de `toint` y parámetros `long`, también en el script opcional 05.
- *El portapapeles solo guarda lo último.* Después de `pbcopy`, una captura de pantalla lo sustituyó por una imagen y **Cmd + V** no pegaba nada en el editor. `pbpaste | head -3` enseña qué hay copiado.
- *En el Eventstream, **Add destination** de la barra crea la caja suelta.* El panel dice «This operation is missing an input to work» y no deja guardar; parece un problema con el nombre, pero falta la línea que la une al flujo. Con el **+** del flujo nace conectada.
- *El asistente de carga llama **First row header** a la opción del encabezado*, y propone un mapeo con el nombre de la tabla (`comercios_mapping`). Si la tabla ya existe con sus tipos, los respeta.
- *OneLake availability viene desactivado en las tablas del Eventhouse.* Para consultar con KQL no hace falta. La documentación de la ontología pide orígenes respaldados por OneLake para los datos estáticos, y el tutorial de Microsoft lo activa nada más crear el Eventhouse, así que la variante B de la ontología puede necesitarlo en `transacciones` y `alertas`. Ojo: mientras está activado no se pueden borrar ni truncar datos de la tabla, ni cambiar el tipo de una columna.

**Decisiones**
- *Haremos las dos variantes de la ontología*, cada una en su elemento: `Ontology_Bretema`, con todo enlazado al Lakehouse, y `Ontology_Bretema_RT`, con Transaccion y Alerta enlazadas al Eventhouse. Así la demo enseña el compromiso entre recorridos por el grafo y tiempo real, y queda resuelta la duda de dónde enlazar las transacciones. Detalle en la [fase 6](paso-a-paso/06-ontologia.md#dos-variantes-dos-ontologías).
- Orden de montaje: primero el Lakehouse con el notebook 01 (fase 1), que hace falta para la variante A, y después el Eventhouse (fase 2).

**Estado de los ajustes del inquilino**
- «Users can create Fabric items»: activado.
- «Users can create Ontology (preview) items»: desactivado al empezar la sesión.

**Pendiente**
- [ ] Activar los ajustes de ontología, agente de datos, Copilot / Azure OpenAI y Fabric Apps, y anotar si algún nombre es distinto al de la guía.
- [x] Fase 1: ejecutar en Fabric el notebook 01 de PySpark y anotar el resultado de las comprobaciones.
- [x] Fase 1: comprobar que en **Tables › dbo** hay once tablas y guardar la captura.
- [ ] El texto del notebook `01_cargar_lakehouse` habla de `Files/datos`, pero la guía sube los CSV a `Files/`. Unificarlo.
- [ ] Fase 1: ejecutar en Fabric `01_crear_tablas_sql`, que solo se ha probado en local. Recrea las mismas tablas, así que se puede lanzar sobre el mismo Lakehouse.
- [x] Actualizar los nombres de la presentación (hecho el 30 de noviembre). Faltan por llevar las capturas de la capacidad, del Lakehouse y del Eventhouse.
- [ ] Decidir si la fase 4 usa `Bretema_EH_queryset` o un conjunto de consultas nuevo (`KQL_Fraude`), y unificar la guía y el guion.
- [x] Fase 2: confirmar las seis cargas con las consultas de comprobación.
- [x] Fase 2: crear `perfil_tarjetas`.
- [x] Fase 2: crear las cinco funciones de `kql/02_funciones.kql`.
- [x] Fase 2: probar las consultas C2, C3 y C5 del histórico. Coinciden con las cifras de la presentación.
- [ ] Probar el resto del bloque C (C1, C4, C6 y C7) cuando se ensaye el guion.
- [ ] Fase 3: crear el Eventstream y arrancar el simulador.
- [ ] Probar una carga con el asistente sobre una tabla creada con el script nuevo (`long`), para confirmar que ya no aparece la columna `_1`.
- [ ] Decidir cuándo y dónde activar **OneLake availability** (previsiblemente en `transacciones` y `alertas`, para la variante B de la ontología) y comprobar si incluye los datos ya cargados.
- [ ] Pausar la capacidad al terminar cada sesión.

---

## 25 de noviembre de 2026 · Datos para Eventhouse y simulador en tiempo real

**Cambio de enfoque.** La demo se construye paso a paso en directo a partir de datos en CSV. El centro pasa a ser un **Eventhouse** con transacciones en tiempo real que se analizan con **KQL**.

**Hecho**
- CSV reorganizados según el patrón del tutorial de ontologías de Microsoft: seis tablas estáticas para el Lakehouse y el histórico de transacciones y alertas para el Eventhouse.
- Coordenadas en `oficinas` y `comercios` para pintar mapas.
- La tarjeta se guarda como texto enmascarado (`**** 0120`) en lugar de `ultimos_digitos`, para que ningún asistente de carga la convierta en número y pierda los ceros. Se han actualizado el notebook 01 y la Fabric App.
- **Simulador en tiempo real** (`simulador/simulador_transacciones.py`). Envía operaciones a un Eventstream por el protocolo de Event Hubs, con cuatro escenarios: ráfaga de fraude en tarjetas que pasaron por Ponte Alta, compra en Portugal, importe inusual y tarjeta bloqueada. Cómo está hecho: [simulador/README.md](../simulador/README.md).
- Notebook `03_simulador_tiempo_real` para lanzarlo desde Fabric.
- Scripts KQL: tablas y mapeo JSON (01), funciones de detección (02), consultas de la demo (03), Real-Time Dashboard (04) y política de actualización opcional (05).
- Guía paso a paso en 8 fases: [docs/paso-a-paso](paso-a-paso/README.md).

**Capturas**
- `assets/capturas/00-github-push-vscode.png`: la subida a GitHub desde la terminal de VS Code. Documentada en [publicar-en-github.md](publicar-en-github.md) y reservada para la presentación.

**Presentación**
- Primera versión: [`Fraude_en_tiempo_real_Banco_Bretema_NTT_DATA.pptx`](presentacion/Fraude_en_tiempo_real_Banco_Bretema_NTT_DATA.pptx), 35 diapositivas (36 desde el 26 de noviembre; los números de abajo son los actuales) con el branding de NTT DATA, hecha sobre la plantilla de la charla «De la capa gold a la capa ontológica». Estructura y lista de capturas: [presentacion/README.md](presentacion/README.md).
- Incluye la captura de la subida a GitHub (recortada, diapositiva 31) y la vista previa local de la consola (diapositiva 29).
- Cinco diapositivas tienen un hueco marcado como **CAPTURA PENDIENTE**: Eventstream (17), panel (23), Activator (24), importación del Turtle (26) y respuesta del agente (28).
- Las cifras de la presentación son las de `scripts/comprobar_historia.py`. Las notas del orador marcan lo que aún no se ha confirmado en Fabric.

**Cómo actualizamos el repositorio**
- La copia de trabajo está en OneDrive: `Eventos/Formacion_NTT_Ontologias/Banco_Bretema_Prevencion_Fraude`.
- Cada cambio llega como un archivo `.patch`, que se aplica desde esa carpeta con `git am ruta/al/archivo.patch` y se sube con `git push`. Así cada cambio entra como un commit con su descripción.
- Antes de cada `git push`, esperar a que OneDrive termine de sincronizar.

**Decisiones**
- *Las alertas en tiempo real se calculan al consultar, con funciones KQL, y no con una política de actualización.* El Eventhouse tiene activada por defecto la ingesta en streaming, y una política de actualización que cruza tablas obliga a desactivarla: la latencia pasaría de 1 o 2 segundos a unos 10. La política queda como opción en `kql/05_opcional_politica_actualizacion.kql`.
- *Transaccion y Alerta se enlazan en la ontología al Eventhouse.* Así la ontología ve también el tiempo real. Contrapartida: no entran en el grafo, que solo admite tablas Delta de Lakehouse o de bases de datos reflejadas. Si se necesita el grafo con transacciones, se cargan también en el Lakehouse con el notebook 01.
- *El simulador se ejecuta en el ordenador*, no en Fabric, para no consumir la F2 con una sesión de notebook abierta. Por defecto envía 2 operaciones por segundo.
- *Las ráfagas del simulador usan tarjetas activas que pasaron por Ponte Alta en octubre*, para que el directo continúe la historia del histórico y la consulta del punto de compromiso tenga sentido.

**Probado**
- Las cifras de la historia salen igual tras añadir coordenadas: los CSV de clientes, cuentas, gestores, transacciones y alertas son idénticos a los anteriores.
- Notebook 01 con PySpark en local: 8 tablas, 2 tablas de la app y las 5 comprobaciones en `OK`.
- Simulador: un minuto con los valores por defecto da 133 operaciones y los 4 escenarios; todas las tarjetas y comercios existen en los CSV y los identificadores no se repiten.
- Cliente de Event Hubs creado con una cadena de conexión de prueba.
- Fabric App: tipos, lint y 53 tests en verde tras renombrar la columna de la tarjeta.

**Pendiente**
- [ ] Probar el envío real al Eventstream con la cadena de conexión de `Bretema_ES` (fase 3) y anotar la latencia.
- [ ] Ejecutar los scripts KQL en `Bretema_EH` y confirmar las cifras del bloque C. Los scripts no se han podido ejecutar en un Eventhouse real todavía.
- [ ] Importar `banco_bretema.ttl` y anotar el resumen de la importación.
- [x] Decidir dónde se enlazan Transaccion y Alerta para la demo del agente: se hacen las dos variantes (decisión del 26 de noviembre).
- [ ] Hacer las capturas pendientes de la presentación y sustituir los huecos (lista en [presentacion/README.md](presentacion/README.md)).
- [x] Repositorio subido a GitHub desde la terminal de VS Code (`git push -u origin main`).

---

## 25 de noviembre de 2026 · Primera versión

**Hecho**
- Banco ficticio **Banco Brétema**, con sede histórica en Santiago de Compostela, y caso de uso de **prevención del fraude con tarjetas**. Logo propio en `assets/`.
- Datos sintéticos con semilla fija y tres historias: el punto de compromiso en la Gasolineira Ponte Alta (Vigo), los falsos positivos por compras en Portugal y el fraude que la regla no vio. Cómo se generaron: [modelo-datos.md](modelo-datos.md#cómo-se-generaron-los-datos).
- Ontología en Turtle con 9 entidades y 12 relaciones, reglas de negocio e instrucciones para el agente de datos.
- Fabric App «Consola de alertas» con la CLI de Rayfin: lee el Lakehouse con un conector y guarda las decisiones en su SQL database.

**Decisiones**
- Experiencia **nueva** de Ontology. La antigua se retira el 31 de enero de 2027.
- Importes como `DOUBLE`, porque el grafo no admite `DECIMAL`.
- Las decisiones de la app vuelven al Lakehouse con un notebook, porque el grafo solo admite tablas Delta de Lakehouse o de bases de datos reflejadas.

---

## Plantilla

```markdown
## AAAA-MM-DD · Título de la sesión

**Hecho**
-

**Decisiones**
- *Qué se decidió.* Por qué.

**Probado**
-

**Problemas y soluciones**
-

**Cifras reales** (latencias, tiempos de carga, consumo de la F2)
-

**Capturas** (guárdalas en `assets/capturas/`)
-

**Pendiente**
- [ ]
```
