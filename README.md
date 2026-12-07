<p align="center">
  <img src="assets/logo-banco-bretema.jpg" alt="Logo de Banco Brétema, sede histórica en Santiago de Compostela" width="420">
</p>

# Banco Brétema · Prevención del fraude en tiempo real con Microsoft Fabric

Datos, simulador y guía para construir **paso a paso** una demo de Microsoft Fabric sobre un banco gallego ficticio:

- **Lakehouse** con los datos estáticos del banco: oficinas, gestores, clientes, cuentas, tarjetas y comercios.
- **Eventhouse** con seis meses de operaciones con tarjeta y alertas de fraude, consultados con **KQL**.
- **Simulador en tiempo real** que envía operaciones nuevas cada segundo a un **Eventstream**, con ráfagas de fraude, compras en Portugal e importes inusuales.
- **Real-Time Dashboard** y **Activator** para ver y avisar del fraude según ocurre.
- **Ontología (Fabric IQ)** y **agente de datos** para preguntar en lenguaje natural.
- **Fabric App** con una consola donde la analista decide sobre cada alerta.

**Banco Brétema** es un banco ficticio con sede histórica en Santiago de Compostela y oficinas en las cuatro provincias gallegas. Todos los datos son sintéticos: clientes, importes, comercios y operaciones son inventados.

## Estado de la demo · Parte 1

La demo se está montando en Fabric fase a fase, y este repositorio se actualiza a la vez. Última actualización: **7 de diciembre de 2026**.

Esto es la **Parte 1**: todo lo de la tabla, con la ontología enlazada al Lakehouse. La **[Parte 2](docs/parte-2.md)** llegará después: la ontología sobre el Eventhouse, para preguntar al agente por lo que está pasando ahora.

| Fase | Qué se monta en Fabric | Estado | Guía con capturas | Material en el repositorio |
| --- | --- | --- | --- | --- |
| 0 | Capacidad F2 y área de trabajo `Bretema` | ✅ Hecha | [Preparación](docs/paso-a-paso/00-preparacion.md) | [Ajustes de Fabric](docs/configuracion-fabric.md) |
| 1 | Lakehouse `Bretema_LH`, 11 tablas Delta | ✅ Hecha | [Lakehouse](docs/paso-a-paso/01-lakehouse.md) | [`datos/`](datos), [`notebooks/`](notebooks) |
| 2 | Eventhouse `Bretema_EH`: 7 tablas, 5 funciones y las primeras consultas | ✅ Hecha | [Eventhouse](docs/paso-a-paso/02-eventhouse.md) | [`kql/`](kql) |
| 3 | Eventstream `Bretema_ES` y simulador en directo | ✅ Hecha: el simulador envía al Eventstream y las operaciones llegan a `transacciones` con 1 segundo de retraso. **Una ráfaga anunciada por el simulador aparece en `fn_rafagas(15m)`** con su tarjeta, clienta y oficina. El simulador **reintenta solo** si pierde la conexión | [Eventstream y simulador](docs/paso-a-paso/03-eventstream-simulador.md) | [`simulador/`](simulador) |
| 4 | Consultas KQL en directo y Real-Time Dashboard | ✅ Hecha: panel `Fraude en directo` con **cinco mosaicos** (tres indicadores, operaciones por minuto y canal, y ráfagas detectadas), con datos del simulador. Otros cuatro mosaicos quedan como opcionales | [KQL y panel](docs/paso-a-paso/04-kql-panel.md) | [`kql/03` y `kql/04`](kql) |
| 5 | Activator: aviso cuando hay una ráfaga | ✅ Hecha: regla «Ráfaga de Fraude» en `ACT_Rafagas` sobre `fn_rafagas(10m)`, cada 5 minutos, con aviso por correo. Probada con el simulador: **15 ráfagas recibidas en cuatro tandas**. Queda guardada y parada. La llegada del correo no se comprobó | [Activator](docs/paso-a-paso/05-activator.md) | |
| 6 | **Ontología** (Fabric IQ) y **agente de datos** | ✅ Hecha: `Ontology_Bretema` creada, importada, con las 9 entidades enlazadas y las 12 relaciones configuradas. Las 9 entidades y las 12 relaciones son aptas para el grafo (cada relación con su tabla, **Use mapping table**). **Grafo materializado**: 9 nodos y 12 aristas. Agente `AG_Bretema` creado y probado: encuentra la Gasolineira Ponte Alta y cuenta las 23 de 27 tarjetas. La ontología sobre el Eventhouse (`Ontology_Bretema_RT`) será la **[Parte 2](docs/parte-2.md)** | [Ontología y agente](docs/paso-a-paso/06-ontologia.md) | [`ontologia/`](ontologia): definición en Turtle y guía |
| 7 | **Fabric App**: consola de alertas | ✅ Hecha: **consola desplegada y funcionando** dentro de Fabric. Lee las alertas del Lakehouse, guarda la decisión de la analista, la decisión vuelve al Lakehouse (acceso directo y notebook 02) y **el agente responde sobre ellas**. Probado con tres decisiones: `AL-00906` (fraude confirmado), `AL-00912` (falso positivo) y `AL-00928` (escalada al gestor) | [Fabric App](docs/paso-a-paso/07-fabric-app.md) | [`app/`](app): código completo de la app |

**Hecha** significa montada en Fabric y comprobada, con sus capturas y con los errores que aparecieron y cómo se resolvieron. **Pendiente** significa que la guía, los scripts y el código están en el repositorio, pero todavía no se han ejecutado en Fabric: pueden necesitar ajustes, como los necesitaron las fases 1 y 2.

Lo que ya está comprobado en Fabric:

- Las once tablas del Lakehouse y las cinco cifras de control del notebook.
- Las seis tablas del Eventhouse, con filas y tipos verificados.
- La cifra central de la historia: **23 de las 27 tarjetas con fraude confirmado pasaron por la Gasolineira Ponte Alta (85,2 %)**, con 93 tarjetas expuestas y el pico de 17 compras de riesgo del 7 de noviembre.

## Lo último: la ontología, el agente, la Fabric App y el tiempo real (3 a 7 de diciembre)

![La ontología Ontology_Bretema en Microsoft Fabric: nueve tipos de entidad y doce relaciones](assets/capturas/61-ontologia-importada.png)

Hecho y documentado con capturas, pantalla a pantalla, en la **[guía de la fase 6](docs/paso-a-paso/06-ontologia.md)**:

1. Activar el ajuste del inquilino y crear la ontología `Ontology_Bretema`.
2. Importar el vocabulario del banco desde [`ontologia/banco_bretema.ttl`](ontologia/banco_bretema.ttl): 9 tipos de entidad y 12 relaciones.
3. Enlazar cada entidad con su tabla del Lakehouse (**Bind data**) y definir su clave.
4. Configurar las doce relaciones y comprobarlas con la exportación ([`ontologia/exportada/Ontology_Bretema.rdf`](ontologia/exportada/Ontology_Bretema.rdf)) y [`scripts/comprobar_ontologia.py`](scripts/comprobar_ontologia.py).
5. Materializar el grafo, con 9 nodos y 12 aristas: las relaciones salían como no aptas (*No Datasource*) y se arreglaron dando a cada una su tabla con **Use mapping table**.
6. Crear el agente de datos `AG_Bretema` sobre la ontología y hacerle las dos primeras preguntas.

![El agente AG_Bretema responde que el comercio donde más coincidieron las tarjetas con fraude es la Gasolineira Ponte Alta](assets/capturas/83-agente-pregunta-ponte-alta.png)

7. Desplegar la Fabric App, la **consola de alertas**, que lee las alertas del Lakehouse ([guía de la fase 7](docs/paso-a-paso/07-fabric-app.md), con los seis errores del despliegue y su solución).

![La consola de alertas dentro de Fabric: 53 alertas pendientes y el detalle de una ráfaga de operaciones](assets/capturas/87-app-consola-de-alertas.png)

8. Registrar la primera decisión en la consola: `AL-00906`, fraude confirmado con bloqueo de tarjeta.

![La pestaña Decididas en la consola, con la primera decisión registrada](assets/capturas/93-app-decididas-en-la-consola.png)

9. Llevar esa decisión de vuelta al Lakehouse (acceso directo y notebook `02_sincronizar_revisiones`) y preguntar al agente por ella.

![El agente responde que hoy se ha registrado una decisión: Javier Rivas Carreira, oficina Vigo Centro, fraude confirmado, con bloqueo de tarjeta](assets/capturas/100-agente-decision-de-la-consola.png)

Con esto el ciclo está completo: la analista decide en la consola y, unos minutos después, el agente lo sabe.

10. Poner en marcha el tiempo real ([guía de la fase 3](docs/paso-a-paso/03-eventstream-simulador.md)): el simulador envía unas 120 operaciones por minuto al Eventstream y llegan a la tabla `transacciones` del Eventhouse con un segundo de retraso.

![El Eventhouse con las operaciones en tiempo real: 415 operaciones, ningún importe vacío y 1 segundo de retraso](assets/capturas/49-eventhouse-transacciones-en-directo.png)

11. Ver una ráfaga en directo (6 de diciembre): el simulador la anuncia en la terminal y la función `fn_rafagas(15m)` del Eventhouse la encuentra, con la tarjeta `TJ-001250`, su clienta y su oficina.

![El resultado de fn_rafagas(15m) en el Eventhouse: una fila con la tarjeta TJ-001250, de Rocío Vidal Otero, oficina Vigo Centro](assets/capturas/51-eventhouse-rafaga-detectada.png)

12. Montar el panel en tiempo real ([guía de la fase 4](docs/paso-a-paso/04-kql-panel.md)): `Fraude en directo`, con cinco mosaicos. La tabla de ráfagas separa las siete del simulador, todas de tarjetas que pasaron por Ponte Alta, de dos clientes normales con tres compras pequeñas.

![El panel Fraude en directo en Fabric: indicadores, operaciones por minuto y canal, y la tabla de ráfagas detectadas](assets/capturas/56-panel-fraude-en-directo.png)

13. Hacer el simulador resistente a los cortes: dos veces se paró con un error de conexión intermitente. Ahora avisa, reintenta durante cinco minutos y sigue; y hay una comprobación de conexión que no enseña la clave ([`scripts/comprobar_conexion_eventstream.py`](scripts/comprobar_conexion_eventstream.py)).

14. Crear la alerta automática ([guía de la fase 5](docs/paso-a-paso/05-activator.md)): una regla de Activator que ejecuta `fn_rafagas(10m)` cada cinco minutos y avisa por correo de cada ráfaga, con el cliente, la oficina y el importe.

![El panel Rules de Fabric: el Activator ACT_Rafagas con la regla Ráfaga de Fraude en marcha](assets/capturas/101-activator-regla-en-marcha.png)

15. Comprobar con el agente el «23 de 27»: acierta las 23 tarjetas de Ponte Alta y, con una pregunta bien acotada, las 27 del total.

16. Comprobar Activator al día siguiente (7 de diciembre): la regla recibió 15 ráfagas en cuatro tandas, una cada cinco minutos. Por el camino se creó una regla de más y se borró la buena por error; está contado, con cómo rehacerla, en la [guía de la fase 5](docs/paso-a-paso/05-activator.md).

![El Activator ACT_Rafagas con las cuatro tandas de eventos y las 15 ráfagas recibidas, cada una con su cliente y su importe](assets/capturas/104-activator-eventos-recibidos.png)

17. Registrar dos decisiones más en la consola y llevarlas al Lakehouse. El notebook falló con un límite de Spark de la capacidad F2 (error 430) antes de copiar las tres revisiones: [qué pasó y cómo se resolvió](docs/paso-a-paso/07-fabric-app.md#el-notebook-no-arranca-límite-de-spark-en-una-f2).

Los tropiezos se quedan en el repositorio a propósito: es una demo para aprender, y sirve ver con qué se encuentra una y cómo se sale.

18. Cerrar el ciclo con las tres decisiones: grafo recargado y el agente responde bien a las dos preguntas del guion. A la primera contestó antes que no había decisiones y, repetida sin cambiar una palabra, las listó: [el detalle](docs/paso-a-paso/07-fabric-app.md#el-agente-ve-las-tres-decisiones-7-de-diciembre).

![El agente AG_Bretema lista las dos decisiones del día con el cliente, la oficina y si se pidió bloquear la tarjeta](assets/capturas/111-agente-decisiones-de-hoy.png)

**La Parte 1 está montada entera en Fabric.** Queda ensayar la demo completa con el guion y llevar las capturas a la presentación. El detalle de cada día está en la **[bitácora](docs/bitacora.md)**.

![Ficha de la entidad Oficina: propiedades enlazadas a la tabla oficinas, relaciones, descripción y sinónimos](assets/capturas/65-ontologia-entidad-oficina.png)

## Parte 2 (próximamente): la ontología sobre datos en tiempo real

En la Parte 1 el agente de datos pregunta al **histórico** (Lakehouse) y el **directo** (Eventhouse) se consulta con KQL, el panel y Activator. Son dos mundos que no se tocan: el agente no ve la ráfaga que acaba de anunciar el simulador.

La Parte 2 los une. Se montará una segunda ontología, `Ontology_Bretema_RT`, con las transacciones y las alertas enlazadas al Eventhouse, y un agente sobre ella, para poder preguntar en lenguaje natural por lo que está pasando ahora. Y para averiguar lo que la documentación no deja claro: si esas entidades entran en el grafo, qué hay que activar en el Eventhouse y cuánto le cuesta a una F2.

La Parte 2 se publicará en **un repositorio aparte**, enlazado desde aquí cuando esté listo. Este se queda con la Parte 1 completa, que es su punto de partida.

👉 **[Qué traerá la Parte 2](docs/parte-2.md)**: qué se va a montar, las preguntas abiertas y de dónde se parte.

## Empieza aquí

👉 **[Guía paso a paso](docs/paso-a-paso/README.md)**, de la preparación de la capacidad F2 a la Fabric App. Cada fase hecha lleva sus capturas de pantalla y un apartado con los errores encontrados.

👉 **[Bitácora](docs/bitacora.md)**: todo lo que se ha hecho, en orden, con las decisiones, lo aprendido y lo pendiente.

👉 **[Presentación](docs/presentacion/README.md)** de la formación, con el branding de NTT DATA.

## La historia que cuentan los datos

1. **Un punto de compromiso.** Entre el 3 y el 11 de octubre de 2026 alguien instaló un lector fraudulento en la **Gasolineira Ponte Alta**, en Vigo. Semanas después, muchas de las tarjetas que repostaron allí sufren ráfagas de compras online de madrugada en comercios extranjeros de alto riesgo. El motor antifraude genera alertas una a una, pero no ve lo que tienen en común. En el directo, el simulador sigue generando ráfagas en tarjetas que pasaron por allí.
2. **Falsos positivos en Portugal.** Los clientes de Pontevedra y Ourense compran en persona al otro lado de la frontera, y la regla de «país inusual» los marca una y otra vez: la mitad de las alertas cerradas son falsos positivos de este tipo.
3. **Fraude que la regla no vio.** Tres tarjetas comprometidas en Ponte Alta tienen compras fraudulentas sin ninguna alerta. Una consulta KQL las encuentra.

## Arquitectura

```mermaid
flowchart LR
    CSV1[CSV estáticos] --> LH[(Lakehouse<br/>Bretema_LH)]
    CSV2[CSV histórico] --> EH[(Eventhouse<br/>Bretema_EH)]
    SIM[Simulador Python] -->|Event Hubs| ES[Eventstream<br/>Bretema_ES] --> EH
    EH --> KQL[Funciones KQL<br/>de detección]
    KQL --> RTD[Real-Time Dashboard]
    KQL --> ACT[Activator]
    LH --> ONT[Ontology]
    EH -.->|Parte 2| ONT
    ONT --> AG[Agente de datos]
    LH --> APP[Fabric App]
```

## Los datos

| CSV | Filas | Va a | Contenido |
| --- | ---: | --- | --- |
| `oficinas.csv` | 24 | Lakehouse y Eventhouse | Oficinas con municipio, provincia y coordenadas |
| `gestores.csv` | 48 | Lakehouse | Dirección y gestión de clientes de cada oficina |
| `clientes.csv` | 2.400 | Lakehouse y Eventhouse | Particulares, autónomos y empresas, con segmento y oficina |
| `cuentas.csv` | 3.194 | Lakehouse | Cuentas corrientes, nómina, ahorro y negocios |
| `tarjetas.csv` | 3.236 | Lakehouse y Eventhouse | Débito y crédito, enmascaradas (`**** 0120`), activas o bloqueadas |
| `comercios.csv` | 294 | Lakehouse y Eventhouse | Locales, online, Portugal y alto riesgo, con coordenadas |
| `transacciones.csv` | 161.462 | Eventhouse | Operaciones del 1 de junio al 24 de noviembre de 2026 |
| `alertas.csv` | 949 | Eventhouse | Alertas del motor antifraude: 53 abiertas y 896 cerradas |

Detalle de columnas y cómo se generaron: [docs/modelo-datos.md](docs/modelo-datos.md). Cómo funciona el simulador: [simulador/README.md](simulador/README.md).

## Estructura del repositorio

```text
├── datos/                      # Los 8 CSV
├── simulador/                  # Simulador en tiempo real, ejemplo de eventos y su documentación
├── kql/
│   ├── 01_tablas.kql           # Tablas, mapeo JSON y perfil de tarjetas
│   ├── 02_funciones.kql        # Ráfagas, alertas en tiempo real, punto de compromiso…
│   ├── 03_consultas_demo.kql   # Consultas de la demo con sus resultados esperados
│   ├── 04_panel_tiempo_real.kql          # Mosaicos del Real-Time Dashboard
│   └── 05_opcional_politica_actualizacion.kql
├── notebooks/
│   ├── 01_crear_tablas_sql.ipynb         # Tablas del Lakehouse con CREATE TABLE (Spark SQL)
│   ├── 01_cargar_lakehouse.ipynb         # Las mismas tablas con PySpark
│   ├── 02_sincronizar_revisiones.ipynb   # Decisiones de la app → Lakehouse
│   └── 03_simulador_tiempo_real.ipynb    # El simulador, ejecutado desde Fabric
├── ontologia/                  # Ontología en Turtle y su guía
├── app/                        # Fabric App «Consola de alertas» (Rayfin)
├── scripts/                    # Generación de los datos y comprobaciones (datos, ontología, conexión, enlaces)
├── docs/
│   ├── paso-a-paso/            # La guía, una fase por archivo
│   ├── bitacora.md             # Diario de la construcción de la demo
│   ├── parte-2.md              # Lo que viene: la ontología sobre el Eventhouse
│   ├── modelo-datos.md
│   ├── guion-demo.md           # Guion para presentarla
│   ├── presentacion/           # Presentación de la formación (PowerPoint, branding NTT DATA)
│   ├── publicar-en-github.md   # Cómo se subió y cómo se actualiza el repositorio
│   └── configuracion-fabric.md
└── assets/                     # Logo y capturas (assets/capturas/)
```

## Requisitos

- Una capacidad de Fabric. Con una **F2** basta; la guía indica cómo ahorrar consumo.
- Permisos de administración de Fabric para activar las previews de Ontology y Fabric Apps.
- Python 3.10 o superior y `pip install azure-eventhub` para el simulador.
- Node.js LTS, solo para la Fabric App.

## Avisos

- **Ontology y Fabric Apps están en preview**; los nombres de las opciones del portal pueden cambiar. Si encuentras diferencias, apúntalas en la bitácora.
- **No regeneres los datos sin necesidad.** La guía y las consultas usan cifras concretas. Si cambias `scripts/generar_datos.py`, ejecuta `scripts/comprobar_historia.py` y actualiza la documentación.
- **La cadena de conexión del Eventstream es una clave.** No la subas al repositorio.
- Los nombres de personas, empresas y comercios son inventados. Cualquier parecido con la realidad es casual.

## Aprende Fabric

Si quieres entender a fondo lo que usa esta demo, estos son los recursos oficiales de Microsoft Learn con los que la preparé:

- [¿Qué es Microsoft Fabric?](https://learn.microsoft.com/fabric/fundamentals/microsoft-fabric-overview?wt.mc_id=studentamb_637257)
- [Inteligencia en tiempo real en Fabric](https://learn.microsoft.com/fabric/real-time-intelligence/overview?wt.mc_id=studentamb_637257): Eventhouse, Eventstream, paneles y Activator.
- [¿Qué es Fabric IQ?](https://learn.microsoft.com/fabric/iq/overview?wt.mc_id=studentamb_637257) y [la ontología](https://learn.microsoft.com/fabric/iq/ontology/overview?wt.mc_id=studentamb_637257), la capa de significado de negocio de la demo.
- [Tutorial de la ontología](https://learn.microsoft.com/fabric/iq/ontology/tutorial-0-introduction?wt.mc_id=studentamb_637257), con datos estáticos en un Lakehouse y en directo en un Eventhouse: el punto de partida de la [Parte 2](docs/parte-2.md).
- [Ruta de aprendizaje: comienza con Microsoft Fabric](https://learn.microsoft.com/training/paths/get-started-fabric/?wt.mc_id=studentamb_637257)
- [Ruta de aprendizaje: inteligencia en tiempo real con Fabric](https://learn.microsoft.com/training/paths/explore-real-time-analytics-microsoft-fabric/?wt.mc_id=studentamb_637257)
- [Certificación Fabric Data Engineer Associate (DP-700)](https://learn.microsoft.com/credentials/certifications/fabric-data-engineer-associate/?wt.mc_id=studentamb_637257) y su [guía de estudio](https://learn.microsoft.com/credentials/certifications/resources/study-guides/dp-700?wt.mc_id=studentamb_637257)

Cada guía de la demo termina con un apartado **Para saber más**, con los enlaces de Microsoft Learn de esa fase.

## Licencia

[MIT](LICENSE). La carpeta `app/` parte de la plantilla de Fabric Apps (Rayfin) de Microsoft, también con licencia MIT.
