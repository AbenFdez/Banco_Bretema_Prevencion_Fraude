# Presentación de la formación

[`Fraude_en_tiempo_real_Banco_Bretema_NTT_DATA.pptx`](Fraude_en_tiempo_real_Banco_Bretema_NTT_DATA.pptx): 38 diapositivas en PowerPoint con el branding de NTT DATA para la formación interna sobre la demo, **Fraude en tiempo real con Microsoft Fabric**. Pensada para una sesión de una hora con demo en directo.

## Cómo está hecha

- Parte de la plantilla de la charla «De la capa gold a la capa ontológica» (`Capa_Ontologica_en_Fabric_NTT_DATA.pptx`): mismos diseños, logo de NTT DATA, tarjetas, mensaje clave al pie y diapositivas de ponente, ¿Preguntas? y ¡Gracias!
- Colores y tipografía de la plantilla: azul `#0072BC`, azul marino `#002B49`, tarjetas `#E8F3FB`, acento amarillo `#FFC000` y Arial. El código va en Courier New.
- De la plantilla se han quitado los diseños de evento que no usa ninguna diapositiva.
- El logo de Banco Brétema solo aparece dentro de la demo, nunca en lugar del de NTT DATA.
- Cada diapositiva lleva notas del orador con lo que hay que contar y con lo que falta por comprobar.
- Las diapositivas con la etiqueta **BACKUP · DEMO** son el plan B por si algo falla en directo.

## Estructura

| N.º | Diapositiva | Bloque |
| ---: | --- | --- |
| 1-3 | Portada, ponente y agenda | Apertura |
| 4 | Parte teórica: del evento a la acción | Teoría |
| 5 | Detectar, entender y actuar | Teoría |
| 6 | Real-Time Intelligence: de la operación al aviso | Teoría |
| 7 | Fabric IQ: una ontología modela conceptos, no tablas | Teoría |
| 8 | Dos orígenes para una ontología | Teoría |
| 9 | Fabric Apps: aplicaciones sobre datos gobernados | Teoría |
| 10 | Arquitectura de la demo | Teoría |
| 11 | Parte práctica: demo de Banco Brétema | Práctica |
| 12 | Caso: Banco Brétema, prevención del fraude | Práctica |
| 13 | Tres historias escondidas en los datos | Práctica |
| 14 | Los datos: ocho CSV en el repositorio | Práctica |
| 15 | Cómo se generaron los datos | Práctica |
| 16 | El simulador de transacciones en tiempo real | Práctica |
| 17 | Cómo llega un evento a Fabric (backup) | Práctica |
| 18 | Ocho fases, unas tres horas | Práctica |
| 19 | Fase 0: el área de trabajo sobre la F2 | Práctica |
| 20 | Eventhouse: histórico y tiempo real en las mismas tablas | Práctica |
| 21 | KQL: detectar una ráfaga en una función | Práctica |
| 22 | El punto de compromiso: Gasolineira Ponte Alta | Práctica |
| 23 | Real-Time Dashboard: «Fraude en directo» (backup) | Práctica |
| 24 | Activator: que el aviso llegue solo (backup) | Práctica |
| 25 | La ontología de Banco Brétema | Práctica |
| 26 | La ontología, ya en Fabric | Práctica |
| 27 | Una entidad por dentro: Oficina | Práctica |
| 28 | Cada entidad, enlazada a su tabla (backup) | Práctica |
| 29 | Preguntas al agente de datos | Práctica |
| 30 | AG_Bretema en acción (backup) | Práctica |
| 31 | La consola de alertas, una Fabric App | Práctica |
| 32 | Cerrar el ciclo: la decisión vuelve a los datos | Práctica |
| 33 | Cómo lo hemos construido | Práctica |
| 34 | Lo que hemos aprendido por el camino | Cierre |
| 35 | Cuidar la capacidad F2 | Cierre |
| 36 | Lo que nos llevamos | Cierre |
| 37-38 | ¿Preguntas? y ¡Gracias! | Cierre |

## Capturas

Las capturas se guardan en [`assets/capturas/`](../../assets/capturas/) con estos nombres. Las pendientes tienen un hueco con borde discontinuo y la etiqueta **CAPTURA PENDIENTE** en su diapositiva: se pega la imagen encima y se borra el hueco. Cada vez que llega una, se anota aquí y en la [bitácora](../bitacora.md).

| Archivo | Qué muestra | Diapositiva | Estado |
| --- | --- | ---: | --- |
| `00-github-push-vscode.png` | Subida del repositorio a GitHub desde la terminal de VS Code (en la diapositiva va recortada) | 33 | ✅ |
| `00-area-de-trabajo-fabric.png` | Área de trabajo `Bretema` recién creada sobre la F2 | 19 | ✅ |
| `00-capacidad-f2-azure.png` | Capacidad F2 en el portal de Azure, activa y en Spain Central (recortada, sin el identificador de la suscripción) | Sin diapositiva todavía | ✅ |
| `10-lakehouse-csv-subidos.png` | Lakehouse `Bretema_LH` con los ocho CSV subidos a `Files` | Sin diapositiva todavía | ✅ |
| `11-lakehouse-y-punto-sql.png` | Lista del área de trabajo: notebook, Lakehouse y su punto de conexión SQL (recorte) | Sin diapositiva todavía | ✅ |
| `12-notebook-con-lakehouse.png` | Notebook `01_cargar_lakehouse` abierto, con el Lakehouse predeterminado y la celda de parámetros | Sin diapositiva todavía | ✅ |
| `13-notebook-comprobaciones-ok.png` | Final del notebook `01_cargar_lakehouse` en Fabric: cinco comprobaciones en `OK` y oficinas con más alertas abiertas | Sin diapositiva todavía | ✅ |
| `14-lakehouse-once-tablas.png` | Las once tablas de `Bretema_LH` en **Tables › dbo** y la celda de parámetros ejecutada | Sin diapositiva todavía | ✅ |
| `20-eventhouse-creado.png` | Eventhouse `Bretema_EH` recién creado, con su base de datos KQL | Sin diapositiva todavía | ✅ |
| `21-eventhouse-queryset-vacio.png` | Conjunto de consultas `Bretema_EH_queryset` abierto y vacío, antes de crear las tablas | Sin diapositiva todavía | ✅ |
| `22-eventhouse-mapeo-json.png` | Mapeo JSON `transacciones_json` creado en el conjunto de consultas | Sin diapositiva todavía | ✅ |
| `23-eventhouse-seis-tablas.png` | Panel del Eventhouse con las seis tablas en las carpetas **Banco** y **Referencia** | Sin diapositiva todavía | ✅ |
| `24-eventhouse-carga-oficinas.png` | Resumen del asistente **Get data** tras cargar `oficinas.csv` en el Eventhouse | Sin diapositiva todavía | ✅ |
| `25-eventhouse-comprobacion-oficinas.png` | Consulta KQL de comprobación sobre `oficinas`: 24 filas y 0 cabeceras | Sin diapositiva todavía | ✅ |
| `26-eventhouse-inspect-comercios.png` | Pantalla **Inspect** del asistente **Get data** con `comercios.csv` | Sin diapositiva todavía | ✅ |
| `27-eventhouse-tabla-comercios.png` | Página de la tabla `comercios` en el Eventhouse: 294 filas, vista previa y detalles | Sin diapositiva todavía | ✅ |
| `28-eventhouse-columnas-int-vacias.png` | Comprobación de tipos tras la primera carga: las columnas `int` vacías | Sin diapositiva todavía | ✅ |
| `29-eventhouse-mapeo-edad_1.png` | Mapeo del asistente: la edad va a la columna `edad_1` | Sin diapositiva todavía | ✅ |
| `30-eventhouse-columnas-corregidas.png` | Esquema corregido: `edad` y `puntuacion_riesgo` como `long` | Sin diapositiva todavía | ✅ |
| `31-eventhouse-comprobacion-final.png` | Comprobación final de la carga del Eventhouse, todo correcto | Sin diapositiva todavía | ✅ |
| `32-eventhouse-perfil-tarjetas.png` | Tabla `perfil_tarjetas` creada con `.set-or-replace`: 3.236 filas | Sin diapositiva todavía | ✅ |
| `33-eventhouse-funciones.png` | Las cinco funciones de detección en **Functions › Fraude** | Sin diapositiva todavía | ✅ |
| `34-eventhouse-punto-compromiso.png` | Resultado de C2: Ponte Alta, 23 de 27 tarjetas (85,2 %) | Prevista para la 22; todavía sin poner | ✅ |
| `35-eventhouse-tarjetas-expuestas.png` | Resultado de C3: 93 tarjetas expuestas, 70 activas y 23 bloqueadas | Sin diapositiva todavía | ✅ |
| `36-eventhouse-grafico-anomalias.png` | Gráfico de anomalías de C5, con el pico de 17 del 7 de noviembre | Sin diapositiva todavía | ✅ |
| `40-eventstream-origen.png` | Lienzo del Eventstream `Bretema_ES` con el origen Custom endpoint | Sin diapositiva todavía | ✅ |
| `41-eventstream-publicado.png` | Eventstream `Bretema_ES` publicado: origen, flujo y destino | Candidata para la 17; todavía sin poner | ✅ |
| `02-ajuste-ontologia-activado.png` | Ajuste del inquilino **Users can create Ontology (preview) items**, activado | Sin diapositiva todavía | ✅ |
| `60-ontologia-vacia.png` | Ontología `Ontology_Bretema` recién creada, vacía, con las opciones de **Get started** | Sin diapositiva todavía | ✅ |
| `61-ontologia-importada.png` | Lienzo de la ontología tras importar el Turtle: entidades y relaciones | 26 | ✅ |
| `62-ontologia-bind-data-inicio.png` | Pantalla inicial de **Bind data** de Oficina: elegir el origen en OneLake catalog | Sin diapositiva todavía | ✅ |
| `63-ontologia-origen-oficinas.png` | La tabla `oficinas` añadida como origen principal (**Primary**) | Sin diapositiva todavía | ✅ |
| `64-ontologia-propiedades-oficina.png` | **Bind data: Properties**: cada propiedad de Oficina con su columna de origen y su tipo (en la diapositiva va recortada) | 28 | ✅ |
| `65-ontologia-entidad-oficina.png` | Pestaña **Configure** de Oficina: propiedades enlazadas, relaciones, descripción y sinónimos | 27 | ✅ |
| `66-ontologia-instancias-oficina.png` | Pestaña **Instances** de Oficina: las oficinas leídas del Lakehouse | Sin diapositiva todavía | ✅ |
| `67-ontologia-catalogo-tablas.png` | Catálogo de OneLake al elegir la tabla: diez tablas y **Show more Tables** | Sin diapositiva todavía | ✅ |
| `68-ontologia-revision-con-clave.png` | Ficha de Revision con la clave `revision_id` definida | Sin diapositiva todavía | ✅ |
| `69-ontologia-relacion-seleccionada.png` | La relación `trabaja_en` seleccionada: el lienzo la resalta | Sin diapositiva todavía | ✅ |
| `70-ontologia-relacion-trabaja-en.png` | Ficha de la relación `trabaja_en`, antes de elegir las propiedades | Sin diapositiva todavía | ✅ |
| `71-ontologia-relacion-configurada.png` | Relación `trabaja_en` configurada: `oficina_id` en los dos lados | Sin diapositiva todavía | ✅ |
| `72-ontologia-lienzo-relaciones.png` | Lienzo con `trabaja_en` entre Gestor y Oficina y el resto de relaciones | Sin diapositiva todavía | ✅ |
| `73-ontologia-configurar-grafo.png` | **Configure Graph**: nueve entidades aptas y la vista previa del grafo | Sin diapositiva todavía | ✅ |
| `74-ontologia-grafo-relaciones-no-aptas.png` | **Configure Graph** con Gestor desplegado: relaciones **Ineligible** y **Not mapped** | Sin diapositiva todavía | ✅ |
| `75-ontologia-relacion-sin-origen-de-datos.png` | El aviso **No Datasource** al pulsar **Ineligible** en una relación | Sin diapositiva todavía | ✅ |
| `76-ontologia-relacion-tabla-de-mapeo.png` | La ficha de `trabaja_en` con **Use mapping table** y la tabla `gestores` | Sin diapositiva todavía | ✅ |
| `77-ontologia-grafo-relacion-apta.png` | **Configure Graph** con `trabaja_en` ya apta | Sin diapositiva todavía | ✅ |
| `78-ontologia-grafo-once-de-doce.png` | **Configure Graph** con once relaciones aptas y una pendiente (flecha gris) | Sin diapositiva todavía | ✅ |
| `79-ontologia-grafo-doce-relaciones-aptas.png` | **Configure Graph** con las doce relaciones aptas | Sin diapositiva todavía | ✅ |
| `80-ontologia-grafo-resumen-proyeccion.png` | **Projection summary** con las doce relaciones | Sin diapositiva todavía | ✅ |
| `84-grafo-materializado.png` | El grafo materializado: nueve nodos y doce aristas | Sin diapositiva todavía | ✅ |
| `85-ontologia-eventhouse-automatico.png` | El Eventhouse que Fabric crea solo junto a la ontología | Sin diapositiva todavía | ✅ |
| `81-agente-instrucciones.png` | `AG_Bretema` con la ontología y las instrucciones | Sin diapositiva todavía | ✅ |
| `82-agente-pregunta-alertas-abiertas.png` | Respuesta a la pregunta 1: 53 alertas abiertas | Sin diapositiva todavía | ✅ |
| `83-agente-pregunta-ponte-alta.png` | Respuesta a la pregunta 2: Gasolineira Ponte Alta (32 transacciones) | Candidata a la 30, a falta de la respuesta con 23 de 27 | ✅ |
| `02-kql-rafagas.png` | Consultas B5 y B6 con una ráfaga | 21 (opcional, sin hueco) | Pendiente |
| `03-panel-fraude-en-directo.png` | Real-Time Dashboard con una ráfaga recién detectada | 23 | Pendiente |
| `04-activator-aviso.png` | Aviso de `ACT_Rafagas` por correo o Teams | 24 | Pendiente |
| `07-agente-respuesta.png` | Respuesta de `AG_Bretema` a la pregunta P2 | 30 | Pendiente |
| `87-app-consola-de-alertas.png` | Consola de alertas desplegada, con una alerta abierta | 31 (sustituye a la vista previa local); en el repo, falta llevarla a la diapositiva | ✅ |
| `86-app-base-de-datos.png` | La SQL database de la app, con `RevisionAlertas` | Sin diapositiva todavía | ✅ |
| `93-app-decididas-en-la-consola.png` | Pestaña «Decididas en la consola», con la primera decisión | 32 (opcional, sin hueco); en el repo, falta llevarla a la diapositiva | ✅ |
| `94-app-acceso-directo-revisionalertas.png` | El acceso directo a las decisiones de la app en el Lakehouse | Sin diapositiva todavía | ✅ |
| `49-eventhouse-transacciones-en-directo.png` | Las operaciones en tiempo real en el Eventhouse | Sin diapositiva todavía | ✅ |
| `44-simulador-en-marcha.png` | El simulador enviando operaciones | Sin diapositiva todavía | ✅ |
| `50-simulador-rafaga-anunciada.png` | La terminal con el aviso de una ráfaga de fraude | 16 (candidata); en el repo, falta llevarla a la diapositiva | ✅ |
| `51-eventhouse-rafaga-detectada.png` | `fn_rafagas(15m)` encuentra la ráfaga anunciada | Sin diapositiva todavía | ✅ |
| `52-eventhouse-rafagas-ponte-alta.png` | Las ráfagas en directo y su paso por Ponte Alta (consulta B6) | Sin diapositiva todavía | ✅ |
| `56-panel-fraude-en-directo.png` | El panel en tiempo real con cinco mosaicos | 23 (candidata, cuando el panel esté completo); en el repo, falta llevarla a la diapositiva | ✅ |
| `45-eventstream-eventos-llegando.png` | La vista previa del Eventstream con los eventos | 17; en el repo, falta llevarla a la diapositiva | ✅ |
| `100-agente-decision-de-la-consola.png` | El agente responde sobre la decisión de la consola | 32 (candidata); en el repo, falta llevarla a la diapositiva | ✅ |
| `98-agente-sin-decisiones-todavia.png` | La primera respuesta del agente, antes de tiempo | Sin diapositiva | ✅ |
| `99-agente-total-de-revisiones.png` | El agente lista la revisión registrada | Sin diapositiva | ✅ |
| `97-grafo-recarga-en-curso.png` | La recarga del grafo en curso | Sin diapositiva | ✅ |
| `96-notebook-02-revisiones-copiadas.png` | El resultado del notebook 02: la decisión, en el Lakehouse | Sin diapositiva todavía | ✅ |
| `95-notebook-02-conectar-lakehouse.png` | El notebook 02 y cómo conectarlo al Lakehouse | Sin diapositiva todavía | ✅ |
| `89-app-decision-formulario.png` | El formulario de decisión relleno | Sin diapositiva todavía | ✅ |
| `92-app-decision-registrada.png` | La consola tras registrar la decisión | Sin diapositiva todavía | ✅ |
| `88-app-elementos-en-el-area-de-trabajo.png` | La app y sus elementos hijos en el área de trabajo | Sin diapositiva todavía | ✅ |

En ninguna captura puede verse la cadena de conexión del Eventstream.

## Qué falta por comprobar

Las cifras de las diapositivas 13, 22 y 29 salen de `scripts/comprobar_historia.py` sobre los CSV. En Fabric están confirmadas las cinco que comprueba el notebook 01 (53 alertas abiertas, 37 tarjetas bloqueadas, 949 alertas, 161.462 transacciones y 93 tarjetas en Ponte Alta) y, en el Eventhouse, la de la diapositiva 22 (23 de 27 tarjetas, 85,2 %), las 93 tarjetas expuestas y el pico de 17 compras del 7 de noviembre; el resto todavía no se ha confirmado en el Eventhouse ni con el agente. Tampoco están medidas las latencias de la diapositiva 20 ni los tiempos de la 18: son los de la guía. Las notas del orador lo indican en cada caso.
