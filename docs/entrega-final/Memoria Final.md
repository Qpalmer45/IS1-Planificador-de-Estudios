# Memoria final

<a name="indice"></a>

**Accesos rápidos** · [Ejecutar StudyPlan](#cómo-ejecutar-studyplan-en-local) · [Alcance entregado](Cierre-del-Sprint-Final.md) · [Resultados de pruebas](#resultados) · [Evidencias por sprint](Matriz-de-evidencias.md) · [Tablero](Extracto-del-tablero.md) · [Documentación](../README.md)

| Apartado | Acceso directo |
|---|---|
| [1. Introducción](#sec1) | [Producto y objetivos](#sec1) |
| [2. Scrum](#sec2) | [Equipo](#scrum1) · [48 historias](#scrum2) · [Reviews](#scrum3) · [Retrospectivas](#scrum4) · [Planificación](#scrum5) · [Product Backlog](#scrum6) · [Sprint Backlog](#scrum7) · [GitHub](#scrum8) |
| [3. Gestión](#sec3) | [Riesgos](#riesgos) · [Revisiones técnicas](#revisiones) · [Seguimiento de hallazgos](../rtf/Seguimiento.md) |
| [4. Estimaciones](#sec4) | [Desviaciones, ajustes y límites](#sec4) |
| [5. Código](#sec5) | [Resultados](#resultados) · [Repetir las pruebas](#repetir) · [Verificación de la entrega](Verificacion-de-la-release.md) |
| [6. Uso de IA](#sec6) | [Ejemplos y decisiones del equipo](#ejemplosia) |
| [7. Aportaciones](#sec7) | [Joaquín](#ficha1) · [Antonio](#ficha2) · [Yong Sheng](#ficha3) · [Andrés](#ficha4) · [Pablo](#ficha5) |

<a name="sec1"></a>

## 1. Introducción

**StudyPlan — Planificador de Estudios** es la denominación del producto. Usamos «StudyPlan» para referirnos a la aplicación y «Planificador de Estudios» para identificar el proyecto académico.

Esta memoria recoge el desarrollo del **Planificador de Estudios**, una aplicación web creada por el Grupo 6 para la asignatura Ingeniería del Software I del curso 2026–2027. El proyecto tiene como finalidad ayudar al estudiante a organizar su trabajo académico a partir de la información que registra sobre sus asignaturas, exámenes, tareas y entregas, disponibilidad, horario de clases y preferencias de estudio.

La aplicación permite gestionar asignaturas y su temario, registrar actividades académicas con fechas límite, introducir las horas lectivas y los periodos no lectivos, generar un plan semanal de estudio y visualizar las sesiones en una vista de siete días. También incorpora objetivos semanales por asignatura, prioridad y dificultad, recordatorios, una lista rápida de pendientes y juegos breves para los descansos. Para su desarrollo se utilizaron Python y Flask en el backend, HTML, CSS y JavaScript en el frontend y SQLite como base de datos, junto con `unittest` y Jest para las pruebas.

[Volver al índice](#indice)

<a name="sec2"></a>

## 2. Scrum

La [matriz de evidencias por sprint](Matriz-de-evidencias.md) enlaza las issues y los cambios de cada periodo y distingue la documentación reconstruida al cierre.

[Volver al índice](#indice)

<a name="scrum1"></a>

### 2.1. Estructura y funcionamiento del equipo Scrum

| Integrante | Rol | Cuenta en GitHub |
|---|---|---|
| Joaquín Palmer Pifarré | Product Owner y desarrollo | `Qpalmer45` |
| Yong Sheng Zhou Zhou | Scrum Master y desarrollo | `YongShengZhouZhou` |
| Antonio Bucciarelli Imbrondone | Desarrollo | `abucci01` |
| Pablo Hernández Roldán | Desarrollo | `HeliosRH` |
| Andrés Fernández Cordero | Desarrollo | `andrfe40` |

#### Organización del trabajo por sprint

| Sprint | Fechas | Duración natural | Qué se trabajó |
|---|---|---:|---|
| [Sprint 1](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-1) | 18 sep. – 2 oct. | 14 días | Definición del producto, primeras historias de usuario y organización del trabajo en GitHub. |
| [Sprint 2](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-2) | 2 – 20 oct. | 18 días | Elección de Flask y SQLite. La revisión recoge el registro, el inicio de sesión y la lista rápida de tareas. La gestión de asignaturas continuó en el siguiente sprint. |
| [Sprint 3](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-3) | 20 oct. – 3 nov. | 14 días | Desarrollo de la gestión de asignaturas y sus apartados individuales. Incorporación de pruebas para comprobar funcionalidades de este sprint y de los anteriores. |
| [Sprint 4](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-4) | 3 – 17 nov. | 14 días | Gestión de tareas, entregas, horarios y recordatorios. Incorporación de la dificultad y la prioridad de las asignaturas como datos para la planificación. |
| [Sprint 5](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-5) | 17 nov. – 1 dic. | 14 días | Generación del plan semanal, reparto de horas y revisión de las historias de usuario a partir de las RTF. |
| [Sprint Final · balance de cierre](Cierre-del-Sprint-Final.md) | 15 dic. (objetivo interno); 18 dic. (entrega oficial) | — | Verificar las correcciones de las RTF, preparar la memoria y entregar mediante una release de GitHub. El alojamiento público se aplazó; la aplicación se ejecuta en local. |

Las duraciones se calcularon a partir de las fechas registradas. El Sprint 2 duró 18 días y los otros cuatro duraron 14. Según recordamos, la presentación se aplazó hasta la siguiente clase y se registró esa fecha como cierre. Véase la [nota sobre la duración del Sprint 2 en la Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-2#duración-del-sprint-2). El [resumen de avance por sprint](Reflexion-final-estimaciones-Sprints-1-a-5.md) reúne la selección y el resultado documentados, incluidos los arrastres.

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Home)

#### Cómo nos coordinamos

Somos cinco y coincidimos en clase, así que muchas decisiones se tomaron hablando. Los Daily Scrum eran conversaciones cortas entre clases o de camino a otra facultad, no reuniones fijas. Cuando no coincidíamos usábamos el grupo de WhatsApp para decir qué llevaba cada uno, avisar de errores y preguntar dudas.

| Herramienta | Para qué la usamos |
| --- | --- |
| WhatsApp | Contacto entre reuniones, avisos de errores y acuerdos rápidos. |
| GitHub Issues | Una ficha por historia de usuario y por cada error que queríamos dejar registrado. |
| GitHub Projects | Ver en qué columna estaba cada historia: por hacer, en progreso, en revisión o completada. |
| Wiki de GitHub | Planning, review y retrospectiva de cada sprint. |
| Repositorio (Git) | Código, pruebas y documentación. |

El punto débil fue que lo hablado en persona o por WhatsApp no siempre se pasó a GitHub. Al preparar esta memoria tuvimos que reconstruir algunas decisiones a partir de commits y fechas de issues. En el apartado [2.8](#28-descripción-del-contenido-del-repositorio-en-github) contamos con más detalle cómo usamos cada función de GitHub.

#### Definición de «Terminado» (Definition of Done)

Una historia de usuario del Planificador de Estudios se considera terminada cuando cumple todos los criterios aplicables de esta lista.

- **Código en GitHub.** El código de la historia está en su rama de trabajo y se integra en `main` del repositorio del proyecto después de la revisión.

- **Revisión por otro integrante.** Al menos un compañero distinto del autor revisa el código antes de integrarlo en `main`.

- **Comprobación en el navegador.** Si la historia afecta a la interfaz, se prueba el flujo en local y se comprueba que funciona sin errores en el navegador.

- **Persistencia y API.**
  - **SQLite.** Si la historia guarda o modifica datos, se comprueba que los cambios se conservan correctamente.
  - **API REST.** Si la historia añade o modifica endpoints, se comprueba que responden como se espera y que la interfaz puede utilizarlos sin errores cuando corresponda.

- **Pruebas automatizadas.** Se implementan las pruebas que correspondan a la historia y se ejecutan con éxito. En el proyecto se usa `unittest` para el backend y Jest para las pruebas de interfaz.

[Volver al índice](#indice)

<a name="scrum2"></a>

### 2.2. Historias de Usuario

**Ir a una historia**

[HU01](#hu01) · [HU02](#hu02) · [HU03](#hu03) · [HU04](#hu04) · [HU05](#hu05) · [HU06](#hu06) · [HU07](#hu07) · [HU08](#hu08) · [HU09](#hu09) · [HU10](#hu10) · [HU11](#hu11) · [HU12](#hu12)

[HU13](#hu13) · [HU14](#hu14) · [HU15](#hu15) · [HU16](#hu16) · [HU17](#hu17) · [HU18](#hu18) · [HU19](#hu19) · [HU20](#hu20) · [HU21](#hu21) · [HU22](#hu22) · [HU23](#hu23) · [HU24](#hu24)

[HU25](#hu25) · [HU26](#hu26) · [HU27](#hu27) · [HU28](#hu28) · [HU29](#hu29) · [HU30](#hu30) · [HU31](#hu31) · [HU32](#hu32) · [HU33](#hu33) · [HU34](#hu34) · [HU35](#hu35) · [HU36](#hu36)

[HU37](#hu37) · [HU38](#hu38) · [HU39](#hu39) · [HU40](#hu40) · [HU41](#hu41) · [HU42](#hu42) · [HU43](#hu43) · [HU44](#hu44) · [HU45](#hu45) · [HU46](#hu46) · [HU47](#hu47) · [HU48](#hu48)


[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Historias_de_usuarios.md)

Recopilación del Product Backlog a partir de las [issues de GitHub](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues). Cada ficha recoge la definición vigente. Las issues conservan también decisiones y estimaciones anteriores. El valor expresa la utilidad de la historia y la prioridad indica el orden de ejecución cuando consta. Las historias absorbidas se estiman dentro de la historia que las integra.

Para garantizar la coherencia funcional y el cumplimiento de los criterios **INVEST** (*Independent, Negotiable, Valuable, Estimable, Small, Testable*) a lo largo de todas las historias de usuario (`HU01`–`HU48`), se establecen las siguientes definiciones base del sistema:

* **Sesión de estudio:** Unidad básica de planificación temporal dentro de StudyPlan. Representa un bloque continuo de tiempo asignado a una **asignatura** (o a una tarea/entrega vinculada a una asignatura), definido por una fecha, hora de inicio, hora de fin y duración en minutos.
  
* *Evolución técnica:* En la fase inicial de generación y visualización (`HU06`, `HU07`, `HU09`), las sesiones se calculan dinámicamente a partir de las restricciones del usuario. Para soportar edición manual (`HU10`), registro de cumplimiento (`HU14`), replanificación (`HU15`) y estadísticas (`HU18`), cada sesión requiere persistencia individual en SQLite con tres estados explícitos: `pendiente`, `completada` y `no_realizada`.
    
* **Disponibilidad semanal neta:** Tiempo útil real disponible para estudiar en una semana concreta. Se obtiene restando a la disponibilidad bruta recurrente del usuario (`HU02`) tanto su horario fijo de clases (`HU05`) como sus compromisos puntuales bloqueados para esa semana (`HU06`).

* **Formulario:** Un formulario es cualquier pantalla, cuadro o conjunto de campos de la aplicación donde el usuario escribe o selecciona datos y pulsa un botón para guardarlos o enviarlos.
  
* **Hitos académicos vs. Objetivos de estudio:**
  * Las **asignaturas** (`HU01`) tienen un objetivo semanal de minutos deseados (`HU13`), dificultad y prioridad (`HU12`).
  * Las **tareas y entregas** (`HU04`) tienen fecha límite y minutos estimados propios.
  * Los **exámenes** (`HU03`, `HU04`) actúan como hitos temporales vinculados a una asignatura: no añaden minutos propios al cálculo, sino que incrementan la urgencia de estudiar su asignatura asociada conforme se acerca su fecha.

* **Independencia y trazabilidad (INVEST):** Aunque las funcionalidades siguen un flujo lógico de datos (gestión de cuenta $\rightarrow$ asignaturas y restricciones $\rightarrow$ motor de planificación $\rightarrow$ visualización y seguimiento), cada historia se especifica y verifica de forma autocontenida mediante datos de prueba aislados, evitando mezclar criterios de aceptación entre historias distintas.

#### 2.2.1. Evaluación de las historias mediante INVEST

Durante el refinamiento del Product Backlog revisamos las 48 historias de usuario con los criterios INVEST. Esta revisión nos ayudó a detectar dependencias, evitar estimaciones duplicadas y decidir qué historias convenía dividir antes de planificarlas.

De las 48 historias, **30 cumplen los seis criterios**, **9 tienen algún criterio condicionado** y **9 se integraron en otras historias**. Por ejemplo, incorporamos el filtro por estado (HU28) y la búsqueda por título (HU29) a la lista de tareas rápidas (HU27). Así, la estimación de HU27 incluye ambas funciones.

De las 21 historias entregadas, solo HU06 presenta independencia parcial. Para generar sesiones de estudio, el planificador necesita una asignatura, una tarea planificable o una entrega planificable. Esta dependencia está documentada en el [análisis INVEST de las historias de usuario](../scrum/Analisis-INVEST-Historias-de-Usuario.md), que recoge la evaluación de cada historia y las propuestas de refinamiento para las que siguen abiertas.

<a name="hu01"></a>

#### HU01 — Gestión de asignaturas

[Volver al catálogo](#scrum2) · [Índice](#indice)

- **Issue:** [Issue #1](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/1)
  
- **Estado:** Terminada (Cerrada en GitHub como `completed` y verificada)
  
- **Historia:** Como usuario, quiero añadir, editar y eliminar asignaturas para indicar qué materias tengo que estudiar.
  
- **Descripción:** El estudiante puede crear, consultar, renombrar y eliminar sus asignaturas. Al borrar una materia se conservan sus tareas y entregas sin asignatura. Si tiene exámenes, primero debe reasignarlos o eliminarlos.
 
- **Valor y prioridad:** Muy alto. Es la entidad raíz del planificador sobre la que se vinculan clases, exámenes, temas y sesiones; prioridad máxima de ejecución.
 
- **Estimación:** 1 día (orientativa; operaciones CRUD básicas con validaciones y aislamiento por cuenta).
 
- **Criterios de aceptación:**
  - **CA01:** El usuario puede crear asignaturas indicando un nombre válido.
  - **CA02:** El usuario puede editar el nombre.
  - **CA03:** Al eliminar una asignatura propia, sus tareas y entregas se conservan sin asignatura. Si tiene exámenes, el sistema impide el borrado y mantiene todos los datos.
  - **CA04:** Cada usuario visualiza y gestiona únicamente sus propias asignaturas.
   
- **Evidencias:** Implementado en `main` (`backend/asignaturas.py`, `templates/index.html`, `static/app.js`) y verificado mediante `tests/test_app.py` y `tests/editar-asignaturas.test.js`. La [prueba de G5-04](../../tests/verificar_g5_04.py) comprueba ambos casos en una copia de la base de la versión `1654226`.


<a name="hu02"></a>

#### HU02 — Disponibilidad semanal

- **Issue:** [Issue #2](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/2)
  
- **Estado:** Preparada. Issue abierta. Pendiente de implementar la disponibilidad recurrente por día de la semana.
 
- **Historia:** Como usuario, quiero definir mi disponibilidad semanal recurrente mediante franjas horarias por día de la semana para que la aplicación sepa cuándo puedo estudiar habitualmente.
 
- **Descripción:** Incluye la configuración de un patrón semanal recurrente (de lunes a domingo) con una o varias franjas horarias disponibles por día en SQLite, evolucionando el selector global único `Desde`/`Hasta` actual del generador. No incluye clases (`HU05`) ni bloqueos puntuales por fecha (`HU06`).
 
- **Valor y prioridad:** Muy alto. Permite personalizar las horas disponibles de cada día de la semana sin depender de una misma franja global para los siete días; prioridad alta para el próximo incremento.
 
- **Estimación:** 1 día (orientativa; incluye persistencia en SQLite, endpoints por usuario, interfaz de franjas por día y pruebas unitarias).
 
- **Criterios de aceptación:**
  - **CA01:** El usuario puede definir una o varias franjas horarias disponibles (hora de inicio y hora de fin) de forma independiente para cada día de la semana (lunes a domingo), pudiendo dejar días sin franjas.
  - **CA02:** El sistema valida que la hora de fin sea posterior a la de inicio (`fin > inicio`) y rechaza o fusiona franjas que se solapen dentro del mismo día.
  - **CA03:** El usuario puede editar y eliminar franjas existentes, conservándose el patrón en SQLite para cualquier semana futura mientras no lo modifique.
  - **CA04:** Cada usuario consulta y modifica únicamente su propia disponibilidad semanal.
   
- **Evidencias:** En `main` existe actualmente una versión inicial simplificada mediante rango único diario (`Desde`/`Hasta`) en `templates/index.html` y `static/plan.js`. Pendiente implementar la disponibilidad granular por día en backend/frontend y sus pruebas automatizadas.

<a name="hu03"></a>

#### HU03 — Registro de exámenes

- **Issue:** [Issue #3](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/3)
  
- **Estado:** Absorbida (Cerrada — funcionalidad consolidada en [HU04](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/4))
 
- **Historia:** Como usuario, quiero registrar exámenes asociados a una asignatura indicando su fecha para organizar mi preparación.
  
- **Descripción:** Funcionalidad integrada íntegramente dentro de `HU04` (*Gestión de tareas, entregas y exámenes*). La antigua regla de «importancia» manual del examen se sustituyó en el modelo vigente por el objetivo semanal de la asignatura vinculada (`HU13`) y la proximidad de la fecha del examen en el generador (`HU06`). No se contabiliza estimación separada.

- **Evidencias:** Consolidada en `HU04` (`#4`).

<a name="hu04"></a>

#### HU04 — Gestión de tareas, entregas y exámenes

- **Issue:** [Issue #4](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/4)
  
- **Estado:** Terminada (Cerrada en GitHub como `completed` y verificada)
  
- **Historia:** Como usuario, quiero registrar, editar y eliminar tareas, entregas y exámenes para integrarlos en mi planificación.
  
- **Descripción:** El estudiante puede crear, consultar, editar y eliminar sus actividades académicas en SQLite. El sistema distingue entre tareas y entregas (con o sin asignatura asociada, fecha límite, minutos estimados totales y objetivo semanal editable) y exámenes (vinculados obligatoriamente a una asignatura propia y con fecha de examen, sin objetivo de minutos independiente). No incluye prioridad manual por actividad (la urgencia se determina por fecha límite/proximidad) ni la lista rápida de To-Dos (`HU27`).
  
- **Valor y prioridad:** Muy alto. Alimenta directamente el motor de planificación semanal y los avisos de próximos eventos; prioridad alta.
- **Estimación:** 2 días (orientativa; abarca formularios, endpoints, validaciones de fechas/pertenencia y pruebas).
  
- **Criterios de aceptación:**
  - **CA01:** El usuario puede crear, editar y eliminar tareas y entregas indicando título, fecha límite, minutos estimados totales y objetivo semanal editable (pudiendo vincularlas o no a una asignatura propia).
  - **CA02:** El usuario puede crear, editar y eliminar exámenes asociados obligatoriamente a una asignatura propia indicando su fecha, sin minutos semanales propios (su dedicación proviene del objetivo semanal de la asignatura sin duplicarse).
  - **CA03:** Al crear o modificar la fecha de una tarea, entrega o examen, el sistema admite la fecha local actual o futura y rechaza fechas anteriores al día actual (permitiendo editar otros campos de actividades ya vencidas sin obligar a cambiar su fecha, según `#48`).
  - **CA04:** Todas las operaciones validan la propiedad en el servidor (SQLite) y rechazan asociaciones o modificaciones sobre asignaturas o actividades de otros usuarios.
   
- **Evidencias:** Implementado en `main` (`backend/tareas.py`, `templates/index.html`, `static/app.js`) y verificado con `tests/test_app.py`, `tests/test_objetivos_semanales.py` y `tests/examenes-form.test.js`.
  
<a name="hu05"></a>

#### HU05 — Horario de clases

- **Issue:** [Issue #5](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/5)
  
- **Estado:** Terminada (Cerrada en GitHub como `completed` y verificada)
  
- **Historia:** Como usuario, quiero introducir mi horario de clases para registrar mis horas lectivas ocupadas.
  
- **Descripción:** Incluye el alta, consulta, edición y borrado de franjas de clases semanales recurrentes (de lunes a domingo) y de días o períodos no lectivos (festivos o vacaciones) en SQLite por cuenta. La exclusión efectiva de estas franjas al generar sesiones corresponde al motor de `HU06`.
  
- **Valor y prioridad:** Muy alto. Define las restricciones académicas fijas del estudiante; prioridad alta.
  
- **Estimación:** 1 día (orientativa; abarca cuadrícula semanal, gestión de períodos libres, validación de intervalos y persistencia).
  
- **Criterios de aceptación:**
  - **CA01:** El usuario puede registrar clases indicando asignatura, día de la semana, hora de inicio y hora de fin, y consultarlas en la vista semanal.
  - **CA02:** El usuario puede editar o eliminar clases existentes, así como registrar y eliminar días o períodos no lectivos (festivos o vacaciones).
  - **CA03:** El sistema valida que la hora de fin sea posterior a la de inicio (`fin > inicio`) y rechaza clases que se solapen en el mismo día.
  - **CA04:** Los datos persisten en SQLite asociados exclusivamente al usuario autenticado.
    
- **Evidencias:** Implementado en `main` (`backend/horarios.py`, `templates/index.html`, `static/app.js`) y verificado mediante `tests/test_app.py` y `tests/test_planificador.py`.

<a name="hu06"></a>

#### HU06 — Generación automática del plan de estudio

- **Issue:** [Issue #6](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/6)
  
- **Estado:** Terminada (Cerrada en GitHub como `completed` y verificada)
  
- **Historia:** Como usuario, quiero generar automáticamente un plan de estudio semanal de 7 días que respete mis restricciones y reparta mis objetivos según prioridad, dificultad y plazos.
  
- **Descripción:** El estudiante puede generar una vista previa de su plan de estudio para siete días a partir de sus asignaturas o de sus tareas y entregas planificables. El plan respeta el rango horario, la duración de sesión y los descansos, así como las clases, los días libres y los bloqueos puntuales que estén registrados. Si los objetivos superan el tiempo disponible, muestra el déficit. El último plan se guarda en el navegador por cuenta, sin guardar sesiones individuales en SQLite.
  
- **Valor y prioridad:** Muy alto. Es el núcleo funcional de la aplicación; prioridad máxima.
  
- **Estimación:** 3 días (orientativa; historia integradora que combina motor de reparto en backend y gestión de bloqueos puntuales en frontend).
  
- **Criterios de aceptación:**
  - **CA01:** El generador asigna primero los objetivos semanales explícitos de asignaturas (`HU13`) y tareas/entregas (`HU04`), evitando clases, días libres (`HU05`), bloqueos puntuales y solapamientos.
  - **CA02:** Los exámenes vinculados (`HU04`) no añaden minutos propios, pero su proximidad adelanta la preparación de su asignatura; el motor puede asignar sesiones adicionales en huecos libres, ponderando la carga según prioridad y dificultad (`HU12`) y la urgencia de las actividades planificables. Si solo hay una asignatura y ninguna actividad compite por los huecos restantes, la asignatura puede recibir todo ese tiempo adicional.
  - **CA03:** Antes de generar, el usuario puede añadir o eliminar franjas ocupadas puntuales (con fecha dentro de los 7 días, inicio, fin y motivo), conservándose en `localStorage` por usuario y mostrándose identificadas en el horario resultante. Se rechazan intervalos inválidos, fechas fuera de la semana y motivos vacíos.
  - **CA04:** Se respetan la duración de sesión y el descanso entre bloques (`HU11`), mostrando un aviso de déficit de minutos cuando los objetivos superan el tiempo disponible.
  - **CA05:** Al volver a abrir la aplicación en el mismo navegador con la misma cuenta, el usuario recupera su último plan generado y los parámetros con los que lo generó. Al cambiar de cuenta, la aplicación muestra únicamente el plan guardado en ese navegador para la cuenta activa, si lo hay.
    
- **Evidencias:** Implementado en `main` (`backend/planificacion.py`, `planificador.py`, `static/plan.js`, `templates/index.html`) y verificado en `tests/test_planificador.py`, `tests/test_reparto_horas.py`, `tests/test_objetivos_semanales.py` y `tests/plan.test.js`.

<a name="hu07"></a>

#### HU07 — Calendario semanal

[Volver al catálogo](#scrum2) · [Índice](#indice)

- **Issue:** [Issue #7](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/7) 
  
- **Estado:** Terminada (Cerrada en GitHub como `completed` y verificada)
  
- **Historia:** Como usuario, quiero visualizar mi planificación mediante un calendario semanal con las horas de inicio y fin de cada sesión para saber qué debo estudiar en cada momento.
  
- **Descripción:** Incluye la vista semanal de 7 días de las sesiones de estudio generadas por `HU06` (mostrada en *Plan de Estudio* y resumida en el bloque *Mi plan de estudio semanal* de *Inicio*), indicando en cada tarjeta su hora de inicio, hora de fin y asignatura o actividad asociada, así como los compromisos puntuales bloqueados.
  
- **Valor y prioridad:** Muy alto. Permite consultar de forma clara y ordenada las sesiones de estudio de la semana; prioridad máxima.
  
- **Estimación:** 2 días (orientativa; abarca vista semanal de 7 días, formateo horario de sesiones, estado vacío y lectura desde almacenamiento local).
  
- **Criterios de aceptación:**
  - **CA01:** Dado un plan de 7 días, el calendario muestra cada fecha con sus sesiones de estudio ordenadas cronológicamente tanto en *Plan de Estudio* como en el resumen de *Inicio*.
  - **CA02:** Cada sesión muestra de forma visible su hora de inicio, hora de fin y la asignatura o actividad correspondiente (indicando el examen o entrega vinculada cuando aplique, o identificando la actividad si no tiene asignatura).
  - **CA03:** Cuando no existe un plan guardado para el usuario activo, se muestra un estado vacío informativo con acceso directo para generarlo, sin representar sesiones ficticias.
  - **CA04:** La consulta del calendario no modifica el plan y muestra únicamente los datos de la cuenta autenticada.
    
- **Evidencias:** Implementado en `main` (`templates/index.html`, `static/plan.js`, `static/style.css`) y verificado mediante `tests/plan.test.js`.

<a name="hu08"></a>

#### HU08 — Priorización automática

- **Issue:** [Issue #8](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/8)
  
- **Estado:** Absorbida (Cerrada como duplicada de [HU06](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/6))
  
- **Historia:** Como usuario, quiero que el planificador priorice automáticamente según proximidad de exámenes, plazos y dificultad/prioridad para optimizar mi estudio.
  
- **Descripción:** Regla interna de ordenación y reparto consolidada íntegramente dentro del motor de `HU06`. No se contabiliza estimación separada.
  
- **Evidencias:** Consolidada en `HU06` (`#6`).

<a name="hu09"></a>

#### HU09 — Horas de inicio y fin de las sesiones

- **Issue:** [Issue #9](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/9)
  
- **Estado:** Absorbida (Funcionalidad integrada en [HU07](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/7))
  
- **Historia:** Como usuario, quiero ver la hora de inicio y fin de cada sesión de estudio para seguir el horario generado.
  
- **Descripción:** La visualización del intervalo horario (`HH:MM–HH:MM`) es un elemento inseparable de cada sesión en el calendario semanal; queda absorbida en `CA02` de `HU07` sin duplicar estimación.
  
- **Evidencias:** Verificado en la vista semanal de `HU07` (`static/plan.js`, `tests/plan.test.js`).

<a name="hu10"></a>

#### HU10 — Edición manual de sesiones

- **Issue:** [Issue #10](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/10)
  
- **Estado:** Propuesta (Abierta — requiere persistencia individual de sesiones en SQLite)
  
- **Historia:** Como usuario, quiero mover o modificar sesiones planificadas cuando tenga un imprevisto para adaptar mi horario.
  
- **Descripción:** Incluye el cambio de fecha, hora de inicio/fin o duración de una sesión individual persistida en SQLite, validando conflictos y conservando los cambios al regenerar otras partes del plan. No cubre el bloqueo previo de franjas antes de generar (ya resuelto en `HU06`).
  
- **Valor y prioridad:** Alto. Aporta flexibilidad tras generar el plan; prioridad media-alta para el incremento de seguimiento de sesiones.
  
- **Estimación:** 2 días (orientativa; incluye modelo persistente de sesiones en SQLite, validación de solapamientos y actualización en `HU07`).
  
- **Criterios de aceptación:**
  - **CA01:** El usuario puede cambiar la fecha, hora de inicio o duración de una sesión propia existente.
  - **CA02:** El sistema comprueba conflictos con clases (`HU05`), descansos (`HU11`) u otras sesiones y rechaza o advierte antes de guardar solapamientos inválidos.
  - **CA03:** La modificación persiste en SQLite por usuario y se refleja inmediatamente en el calendario semanal (`HU07`), protegiendo las sesiones editadas o completadas frente a futuras regeneraciones.
  - **CA04:** Un usuario no puede consultar ni modificar sesiones pertenecientes a otras cuentas.
    
- **Evidencias:** Pendiente de implementación (actualmente las sesiones de `HU06`/`HU07` se almacenan solo como vista previa en `localStorage`).
  
<a name="hu11"></a>

#### HU11 — Descansos entre sesiones

- **Issue:** [Issue #11](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/11)
  
- **Estado:** Terminada. Issue cerrada como completada tras verificar sus criterios.
  
- **Historia:** Como usuario, quiero configurar la duración de los descansos entre sesiones de estudio para adaptar el plan a mi ritmo.
  
- **Descripción:** Incluye la selección de minutos de descanso entre bloques consecutivos de estudio en el formulario de planificación y su conservación en el navegador junto con los parámetros del plan. La inserción efectiva de los intervalos de separación entre sesiones corresponde al motor de `HU06`.
  
- **Valor y prioridad:** Alto. Mejora la viabilidad y el realismo del horario generado; implementada junto al núcleo planificador.
  
- **Estimación:** 1 día (orientativa; campo de configuración, validación de valores enteros no negativos y consumo por `HU06`).
  
- **Criterios de aceptación:**
  - **CA01:** El usuario puede establecer la duración del descanso entre sesiones en minutos (admitiendo `0` para sesiones sin pausa y valores enteros válidos).
  - **CA02:** El valor configurado se conserva en el navegador asociado al usuario actual y se envía al generador (`HU06`) para separar bloques consecutivos.
  - **CA03:** Se rechazan valores negativos o no numéricos con mensajes comprensibles.
- **Evidencias:** Implementado en `main` (`templates/index.html`, `static/plan.js`, `planificador.py`) y verificado en `tests/test_planificador.py` y `tests/plan.test.js`.

<a name="hu12"></a>

#### HU12 — Dificultad y prioridad de asignaturas

- **Issue:** [Issue #12](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/12)
  
- **Estado:** Terminada (Cerrada en GitHub como `completed` y verificada)
  
- **Historia:** Como usuario, quiero indicar la dificultad y prioridad de mis asignaturas para que el planificador distribuya mejor el tiempo de estudio disponible.
  
- **Descripción:** Incluye la configuración y edición de los niveles de dificultad y prioridad en cada asignatura (`HU01`) guardados en SQLite por usuario. Las actividades académicas con plazo (`HU04`) se ordenan por proximidad de fecha límite sin campo de prioridad manual, y la prioridad de los To-Dos rápidos (`HU27`) es meramente visual y no interviene en el planificador. El reparto efectivo pertenece a `HU06`.
  
- **Valor y prioridad:** Alto. Personaliza el reparto automático del tiempo sobrante entre materias.
- **Estimación:** 1 día (orientativa; campos en modelo SQLite de asignaturas, formulario y validación).
  
- **Criterios de aceptación:**
  - **CA01:** El usuario puede asignar y modificar un nivel válido de dificultad y un nivel válido de prioridad al crear o editar cada asignatura propia.
  - **CA02:** Los valores se persisten en SQLite asociados a la asignatura y al usuario autenticado, aplicando valores por defecto válidos si no se especifican.
  - **CA03:** Se rechazan niveles fuera de la escala permitida y se impide modificar asignaturas de otros usuarios.
   
- **Evidencias:** Implementado en `main` (`backend/asignaturas.py`, `templates/index.html`, `static/app.js`) y verificado en `tests/test_app.py`, `tests/editar-asignaturas.test.js` y `tests/test_reparto_horas.py`.

<a name="hu13"></a>

#### HU13 — Horas deseadas por asignatura

[Volver al catálogo](#scrum2) · [Índice](#indice)

- **Issue:** [Issue #13](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/13)
  
- **Estado:** Terminada (Cerrada en GitHub como `completed` y verificada)
  
- **Historia:** Como usuario, quiero fijar y cambiar los minutos semanales deseados de cada asignatura para que el planificador reserve esa dedicación.
  
- **Descripción:** Incluye el campo de objetivo semanal en minutos (`0` a `10080`) al crear o editar una asignatura en SQLite, donde `0` indica reparto automático según tiempo disponible y prioridad/dificultad. Los exámenes vinculados (`HU04`) toman su tiempo de este objetivo sin sumar horas duplicadas. La asignación de bloques corresponde a `HU06`.
  
- **Valor y prioridad:** Muy alto. El objetivo expresa cuántos minutos queremos reservar a la materia si caben. Una vez cubierta esa reserva, la materia puede recibir tiempo adicional. Si los huecos son insuficientes, el plan indica cuántos minutos faltan.
  
- **Estimación:** 1 día (orientativa; campo en SQLite, validación de rango entero y consumo por `HU06`).
  
- **Criterios de aceptación:**
  - **CA01:** El usuario puede establecer y editar el objetivo de minutos semanales al crear o modificar una asignatura.
  - **CA02:** El sistema persiste el valor en SQLite por usuario y valida que sea un número entero entre `0` y `10080` (interpretando `0` como reparto automático).
  - **CA03:** Se rechazan valores negativos, decimales o superiores a `10080`, así como modificaciones sobre asignaturas de otros usuarios.
    
- **Evidencias:** Implementado en `main` (`backend/asignaturas.py`, `templates/index.html`, `static/app.js`) y verificado mediante `tests/test_objetivos_semanales.py` y `tests/editar-asignaturas.test.js`.

<a name="hu14"></a>

#### HU14 — Sesiones completadas y estado de seguimiento

- **Issue:** [Issue #14](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/14)
  
- **Estado:** Propuesta (Abierta — requiere persistencia individual de sesiones en SQLite)
  
- **Historia:** Como usuario, quiero registrar el resultado de mis sesiones de estudio como completadas o no realizadas para llevar un seguimiento real de mi planificación.
  
- **Descripción:** Incluye el cambio de estado de cada sesión individual persistida en SQLite entre `pendiente`, `completada` y `no_realizada` (así como la reversión de estado en caso de error), reflejándose visualmente en el calendario (`HU07`). Requiere incorporar la persistencia individual de sesiones en SQLite en este incremento.
  
- **Valor y prioridad:** Medio. Habilita el seguimiento del progreso real y alimenta las estadísticas (`HU18`) y la replanificación (`HU15`); prioridad media tras consolidar el núcleo de planificación.
  
- **Estimación:** 1,5 días en el catálogo, contando la persistencia individual en SQLite, las rutas de cambio de estado y la actualización visual. La issue #14 recogía 1 día para marcar y mostrar el estado.
  
- **Criterios de aceptación:**
  - **CA01:** El usuario puede marcar una sesión propia como `completada` o `no_realizada`, así como devolverla a `pendiente` si la marcó por error.
  - **CA02:** El estado seleccionado persiste en SQLite asociado a la sesión y al usuario autenticado tras recargar o iniciar sesión en otro navegador, reflejándose visualmente en el calendario (`HU07`).
  - **CA03:** Repetir la misma actualización de estado es idempotente y no duplica sesiones ni tiempos contabilizados; al regenerar planes futuros se conservan las sesiones ya marcadas.
  - **CA04:** Un usuario no puede consultar ni modificar el estado de sesiones pertenecientes a otras cuentas.
    
- **Evidencias:** Pendiente de implementación (actualmente las sesiones de `HU06`/`HU07` son vistas previas en `localStorage` sin tabla de sesiones en SQLite).

<a name="hu15"></a>

#### HU15 — Replanificación de sesiones pendientes

- **Issue:** [Issue #15](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/15)
  
- **Estado:** Propuesta (Abierta)
  
- **Historia:** Como usuario, quiero replanificar mis sesiones vencidas no realizadas en futuras franjas disponibles para recuperar el estudio pendiente.
  
- **Descripción:** Incluye la detección explícita de sesiones en estado `no_realizada` o vencidas en estado `pendiente` (excluyendo sesiones futuras aún no llegadas) y su recolocación automática en huecos disponibles futuros respetando clases (`HU05`), disponibilidad (`HU02`), descansos (`HU11`) y fechas límite (`HU04`).
  
- **Valor y prioridad:** Medio. Permite recuperar estudio perdido sin rehacer manualmente todo el horario; prioridad media tras `HU14`.
  
- **Estimación:** 2 días (orientativa; detección de sesiones elegibles, búsqueda de huecos sin solapamientos y protección frente a duplicados).
  
- **Criterios de aceptación:**
  - **CA01:** El sistema identifica únicamente las sesiones propias marcadas como `no_realizada` o vencidas en estado `pendiente`, sin alterar sesiones `completadas` ni sesiones futuras.
  - **CA02:** Al ejecutar la replanificación, los minutos pendientes se recolocan en franjas disponibles futuras respetando clases, bloqueos, descansos y plazos de entrega.
  - **CA03:** Si el tiempo libre disponible en el horizonte elegido no basta para absorber todas las sesiones pendientes, se informa claramente del déficit de minutos.
  - **CA04:** Ejecutar la replanificación varias veces no duplica sesiones ya recolocadas y mantiene el aislamiento entre usuarios.
    
- **Evidencias:** Pendiente de implementación.

<a name="hu16"></a>

#### HU16 — Perfil y preferencias de aprendizaje

- **Issue:** [Issue #16](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/16)
  
- **Estado:** Terminada (Cerrada en GitHub como `completed` y verificada).
  
- **Historia:** Como usuario, quiero configurar un perfil de aprendizaje con mis preferencias de estudio para personalizar la generación de mis sesiones.
  
- **Descripción:** Incluye la configuración en SQLite por usuario de parámetros académicos de estudio: duración estándar preferida por bloque de estudio (en minutos) y franja horaria preferente de concentración (mañana, tarde o noche), sin duplicar la configuración de descansos (`HU11`) ni mezclarse con la personalización visual del avatar. Su aplicación efectiva en el reparto pertenece a `HU06`.
  
- **Valor y prioridad:** Medio. Adapta el tamaño y ubicación de las sesiones a los hábitos del estudiante; prioridad media-baja.
  
- **Estimación:** 2 días (orientativa; formulario de preferencias, persistencia en SQLite e integración con el generador `HU06`).
  
- **Criterios de aceptación:**
  - **CA01:** El usuario puede configurar y modificar su duración preferida de sesión (validando un rango entero positivo) y su franja horaria preferente de concentración.
  - **CA02:** Las preferencias se guardan en SQLite asociadas al usuario autenticado y se aplican como parámetros por defecto al generar nuevos planes (`HU06`).
  - **CA03:** Si el usuario no ha configurado un perfil personalizado, el sistema aplica valores predeterminados válidos sin errores y aísla los datos entre cuentas.
    
- **Evidencias:** Implementado en `main` (`backend/planificacion.py`, `planificador.py`, `templates/index.html`, `static/plan.js`, `static/style.css`) y verificado mediante `tests/test_preferencias_estudio.py` y `tests/preferencias-estudio.test.js` (suite completa `npm run test:all` ejecutada con éxito).

<a name="hu17"></a>

#### HU17 — Importación del horario mediante imagen

- **Issue:** [Issue #17](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/17)
  
- **Estado:** Propuesta (Abierta)
  
- **Historia:** Como usuario, quiero subir una imagen de mi horario académico para que la aplicación detecte mis clases y pueda confirmarlas sin introducirlas una a una.
  
- **Descripción:** Incluye la subida de una imagen (PNG/JPG/WebP), la extracción asistida de propuestas de asignaturas, días y franjas horarias, y una pantalla de revisión manual antes de guardarlas en el horario de clases (`HU05`). No garantiza reconocimiento automático sin confirmación del usuario.
  
- **Valor y prioridad:** Bajo. Comodidad opcional de incorporación inicial, dado que el horario puede registrarse manualmente en `HU05`; prioridad baja.
  
- **Estimación:** 3 días (orientativa; sujeta a prueba técnica previa de librería OCR y reglas de revisión).
  
- **Criterios de aceptación:**
  - **CA01:** El usuario puede subir una imagen en formato válido (`PNG`, `JPG`, `WebP`) dentro del límite de tamaño permitido, rechazándose archivos inválidos o dañados con mensajes claros.
  - **CA02:** El sistema extrae propuestas estructuradas de días y franjas horarias y las presenta en un formulario editable antes de persistirlas.
  - **CA03:** El usuario puede corregir, descartar o confirmar las clases detectadas, guardándose en SQLite bajo su cuenta y evitando duplicar franjas ya existentes.
    
- **Evidencias:** Pendiente de implementación.

<a name="hu18"></a>

#### HU18 — Estadísticas y seguimiento del estudio

- **Issue:** [Issue #18](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/18)
  
- **Estado:** Propuesta (Abierta)
  
- **Historia:** Como usuario, quiero consultar un resumen semanal de mi actividad de estudio para conocer el tiempo dedicado por asignatura y mi grado de cumplimiento.
  
- **Descripción:** Incluye un panel semanal (de lunes a domingo según fecha local) con cuatro indicadores calculados a partir de las sesiones persistidas en SQLite: tiempo total planificado en sesiones `completadas`, desglose por asignatura (agrupando tareas sin materia bajo «Sin asignatura»), recuento de sesiones `completadas` frente a `no_realizada`, y número y nombres de asignaturas distintas estudiadas. No incluye cronómetro de tiempo real (`#55`), gráficos avanzados ni históricos multianuales. Absorbe `HU22`, `HU24` y `HU25`.
  
- **Valor y prioridad:** Medio. Permite evaluar el cumplimiento semanal del plan; prioridad media tras disponer de sesiones con estado (`HU14`).
  
- **Estimación:** 3 días (orientativa; consolidando en una única entrega los indicadores de `HU22`, `HU24` y `HU25`).
  
- **Criterios de aceptación:**
  - **CA01:** El usuario consulta los indicadores correspondientes a la semana en curso (lunes a domingo), calculando las horas estudiadas únicamente a partir de la duración planificada de las sesiones marcadas como `completada`.
  - **CA02:** Se muestra el desglose de tiempo estudiado por asignatura (incluyendo la categoría «Sin asignatura» si existen sesiones de tareas no vinculadas a materia), cuya suma coincide con el total semanal.
  - **CA03:** Se muestra el número de sesiones `completadas` y el número de sesiones marcadas explícitamente como `no_realizada` (excluyendo las sesiones `pendientes`), así como el número y nombre de las asignaturas distintas con al menos una sesión completada.
  - **CA04:** Si no hay sesiones completadas en la semana, el tiempo estudiado y el número de asignaturas estudiadas son cero. El contador de sesiones no realizadas muestra cuántas sesiones se marcaron como `no_realizada` en esa semana. Si no hay sesiones de ningún tipo, todos los contadores muestran cero. Las métricas solo incluyen datos del usuario autenticado y se actualizan al modificar o eliminar sus sesiones.
- **Evidencias:** Pendiente de implementación (requiere tabla persistente de sesiones de `HU14`).
  
<a name="hu19"></a>

#### HU19 — Recordatorios

[Volver al catálogo](#scrum2) · [Índice](#indice)

- **Issue:** [Issue #19](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/19)
  
- **Estado:** Terminada (Cerrada en GitHub como `completed` y verificada)
  
- **Historia:** Como usuario, quiero recibir recordatorios dentro de la aplicación sobre mis próximos exámenes, tareas y entregas para no olvidar fechas importantes.
  
- **Descripción:** Incluye la generación y visualización de avisos internos en el panel *Inicio* para tareas, entregas y exámenes (`HU04`) próximos según el margen de antelación configurado por el usuario en SQLite (selector rápido en interfaz de mismo día, `1`, `3`, `7`, `14`, `30` o `60` días; validación en API entre `0` y `365` días; valor por defecto `7` días). No incluye notificaciones push, correos electrónicos ni recordatorios de sesiones de estudio individuales.
  
- **Valor y prioridad:** Bajo-medio. Facilita detectar entregas y exámenes cercanos desde el panel principal.
  
- **Estimación:** 2 días (orientativa; detección de eventos próximos, filtro por ventana de antelación y configuración persistente por usuario).
  
- **Criterios de aceptación:**
  - **CA01:** El panel *Inicio* muestra los recordatorios de tareas, entregas y exámenes propios cuya fecha cae dentro de la ventana de antelación configurada por el usuario (por defecto `7` días).
  - **CA02:** Cada recordatorio identifica claramente el título del evento, su tipo, la fecha y la asignatura asociada (si la tiene).
  - **CA03:** El usuario puede modificar los días de antelación desde *Inicio* sin recargar la página, validándose en el servidor el rango entero `0–365` días y persistiendo la preferencia en SQLite por usuario.
  - **CA04:** Los recordatorios y su configuración están aislados por cuenta autenticada y no muestran eventos de otros usuarios.
    
- **Evidencias:** Implementado en `main` (`backend/recordatorios.py`, `templates/index.html`, `static/app.js`) y verificado mediante `tests/test_configuracion_recordatorios.py`, `tests/test_app.py` y `tests/examenes-form.test.js`.

<a name="hu20"></a>

#### HU20 — Registro de usuario

- **Issue:** [Issue #20](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/20)

- **Estado:** Terminada (Cerrada en GitHub como `completed` y verificada)

- **Historia:** Como usuario, quiero poder registrarme con una cuenta propia para guardar mi planificación y acceder a ella posteriormente.

- **Descripción:** Incluye el alta de nuevas cuentas mediante nombre/usuario, correo electrónico y contraseña en SQLite, habilitando el aislamiento de todos los datos académicos y de planificación por usuario. No incluye recuperación de contraseña (`HU43`).

- **Valor y prioridad:** Alto (base transversal). Aunque no es una función específica de estudio, resulta indispensable para persistir y aislar los datos de cada estudiante.

- **Estimación:** 2 días (orientativa; formulario, validaciones de correo/contraseña y almacenamiento seguro en SQLite).

- **Criterios de aceptación:**
  - **CA01:** El usuario puede crear una cuenta nueva introduciendo datos válidos (usuario, correo con formato válido y contraseña conforme a la política de la aplicación).
  - **CA02:** El sistema rechaza correos ya registrados o campos vacíos/inválidos mostrando mensajes comprensibles sin crear duplicados.
  - **CA03:** Las credenciales se almacenan de forma segura (hash de contraseña, nunca en texto plano) y todos los registros posteriores quedan vinculados exclusivamente a esa cuenta.

- **Evidencias:** Implementado en `main` (`backend/auth.py`, `templates/login.html` / `templates/registro.html`) y verificado mediante `tests/test_app.py`.

<a name="hu21"></a>

#### HU21 — Inicio de sesión

- **Issue:** [Issue #22](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/22)

- **Estado:** Terminada (Cerrada en GitHub como `completed` y verificada)

- **Historia:** Como usuario, quiero iniciar y cerrar sesión para acceder de forma privada a mi cuenta y a mi planificación guardada.

- **Descripción:** Incluye la autenticación mediante credenciales registradas, gestión de sesión de usuario en Flask, cierre de sesión y bloqueo de acceso a vistas y endpoints privados para usuarios no autenticados.

- **Valor y prioridad:** Alto (base transversal). Permite recuperar y proteger los datos privados de cada cuenta; entregada en el Sprint 2 junto con el registro.

- **Estimación:** 1 día (orientativa; verificación de credenciales, sesión activa y control de acceso).

- **Criterios de aceptación:**
  - **CA01:** El usuario puede iniciar sesión con sus credenciales válidas y acceder a sus asignaturas, horarios, tareas y planificación.
  - **CA02:** Ante credenciales incorrectas o inexistentes, el sistema deniega el acceso e informa mediante un mensaje claro sin exponer datos internos.
  - **CA03:** El usuario puede cerrar sesión en cualquier momento; las rutas y APIs privadas rechazan peticiones sin sesión autenticada.

- **Evidencias:** Implementado en `main` (`backend/auth.py`, `templates/login.html`, `static/app.js`) y verificado mediante `tests/test_app.py`.

<a name="hu22"></a>

#### HU22 — Horas estudiadas semanalmente

- **Issue:** [Issue #23](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/23)

- **Estado:** Absorbida (Cerrada como duplicada de [HU18](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/18))

- **Historia:** Como usuario, quiero consultar el total de horas estudiadas durante la semana para evaluar mi dedicación.

- **Descripción:** Indicador consolidado íntegramente como criterio de aceptación dentro del panel semanal de `HU18` (*Estadísticas y seguimiento del estudio*). No se estima ni desarrolla por separado.

- **Evidencias:** Absorbida documentalmente en `HU18` (`#18`).

<a name="hu23"></a>

#### HU23 — Apartado individual por asignatura

- **Issue:** [Issue #24](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/24)

- **Estado:** Terminada (Cerrada en GitHub como `completed` y verificada)

- **Historia:** Como usuario, quiero disponer de un apartado individual para cada asignatura para consultar y organizar de forma separada la información de cada materia.

- **Descripción:** Incluye una vista de detalle filtrada por asignatura accesible desde la lista de materias (`HU01`), mostrando sus parámetros configurados (`HU12`, `HU13`), temario (`HU26`) y actividades o exámenes vinculados (`HU04`).

- **Valor y prioridad:** Alto. Facilita organizar el contenido y seguimiento específico de cada materia.

- **Estimación:** 1 día (orientativa; navegación por asignatura y consultas filtradas por materia y usuario).

- **Criterios de aceptación:**
  - **CA01:** Cada asignatura creada dispone de su propio apartado o vista individual accesible desde la lista de asignaturas.
  - **CA02:** El apartado muestra exclusivamente la información, temas y actividades asociadas a la asignatura seleccionada.
  - **CA03:** El usuario solo puede acceder a los apartados de sus propias asignaturas, rechazándose el acceso a materias de otras cuentas.

- **Evidencias:** Implementado en `main` (`backend/asignaturas.py`, `templates/index.html`, `static/app.js`) y verificado mediante `tests/test_app.py`.

<a name="hu24"></a>

#### HU24 — Seguimiento de sesiones de estudio

- **Issue:** [Issue #25](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/25)

- **Estado:** Absorbida (Cerrada como duplicada de [HU18](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/18))

- **Historia:** Como usuario, quiero ver cuántas sesiones he completado y cuántas no he realizado en la semana para medir mi cumplimiento.

- **Descripción:** Recuento de sesiones `completadas` y `no_realizada` consolidado dentro de `HU18` (*Estadísticas y seguimiento del estudio*), apoyándose en el registro de estado de `HU14`. No se estima por separado.

- **Evidencias:** Absorbida documentalmente en `HU18` (`#18`).

<a name="hu25"></a>

#### HU25 — Asignaturas estudiadas semanalmente

[Volver al catálogo](#scrum2) · [Índice](#indice)

- **Issue:** [Issue #26](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/26)

- **Estado:** Absorbida (Cerrada como duplicada de [HU18](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/18))

- **Historia:** Como usuario, quiero consultar el número y nombre de las asignaturas distintas estudiadas en la semana para comprobar si reparto bien mi estudio.

- **Descripción:** Indicador consolidado íntegramente dentro de `HU18` (*Estadísticas y seguimiento del estudio*). No se estima ni desarrolla por separado.

- **Evidencias:** Absorbida documentalmente en `HU18` (`#18`).
  
<a name="hu26"></a>

#### HU26 — Gestión del temario por asignatura

- **Issue:** [Issue #27](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/27)

- **Estado:** Terminada (Cerrada en GitHub como `completed` y verificada)

- **Historia:** Como usuario, quiero añadir y gestionar el temario de cada asignatura marcando los temas pendientes o estudiados para controlar los contenidos que me faltan por preparar.

- **Descripción:** Incluye el alta, consulta, edición, borrado y cambio de estado (`pendiente` / `estudiado`, con posibilidad de reversión) de los temas asociados a cada asignatura propia dentro de su apartado individual (`HU23`) en SQLite.

- **Valor y prioridad:** Alto. Permite desglosar el contenido de cada materia y seguir su avance.

- **Estimación:** 1 día (orientativa; operaciones CRUD de temas vinculados a asignaturas, estado y validación de pertenencia).

- **Criterios de aceptación:**
  - **CA01:** El usuario puede añadir, editar y eliminar temas o contenidos dentro de cualquiera de sus asignaturas propias.
  - **CA02:** El usuario puede marcar cada tema como estudiado o devolverlo a pendiente, consultando claramente qué contenidos quedan por estudiar.
  - **CA03:** El sistema rechaza títulos vacíos y garantiza en SQLite que ningún usuario pueda consultar o modificar el temario de asignaturas ajenas.

- **Evidencias:** Implementado en `main` (`backend/asignaturas.py`, `templates/index.html`, `static/app.js`) y verificado mediante `tests/test_app.py`.

<a name="hu27"></a>

#### HU27 — Lista de To-Dos

- **Issue:** [Issue #29](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/29)

- **Estado:** Terminada. Gestión de To-Dos, filtro por estado y búsqueda por título verificados.

- **Historia:** Como usuario, quiero anotar y gestionar mis tareas rápidas sin fecha límite obligatoria y localizarlas por estado o por título para encontrar la que necesito cuando la lista crece.

- **Descripción:** El usuario puede crear, editar y borrar notas rápidas, marcarlas como completadas o devolverlas al estado pendiente. Las notas se guardan en SQLite por cuenta. En la vista *To-Dos Rápidos*, el usuario puede filtrar por estado y buscar por título, por separado o a la vez. El filtro procede de `HU28` y la búsqueda de `HU29`. Las actividades académicas con fecha límite se gestionan en `HU04` y la planificación automática en `HU06`.

- **Valor y prioridad:** Medio. Facilita anotar recordatorios o tareas rápidas del día a día sin sobrecargar el planificador académico.

- **Estimación:** 3 días para la gestión de notas, el filtro por estado (HU28), la búsqueda por título (HU29) y las pruebas de su combinación.

- **Criterios de aceptación:**
  - **CA01:** El usuario puede crear un nuevo To-Do con título válido, editar su texto y eliminarlo.
  - **CA02:** El usuario puede marcar un To-Do como completado o desmarcarlo a pendiente, diferenciándose visualmente ambos estados.
  - **CA03:** La API valida las entradas (rechazando títulos vacíos o valores no booleanos en el estado, y devolviendo `404` si el elemento no existe o pertenece a otra cuenta) y persiste los datos en SQLite por usuario.
  - **CA04:** El usuario puede alternar entre «Todas», «Pendientes» y «Completadas». «Todas» muestra los To-Dos de ambos estados. Cada uno de los otros dos filtros muestra únicamente los To-Dos del estado elegido.
  - **CA05:** Al escribir parte de un título, se muestran los To-Dos cuyo título contiene ese texto, sin distinguir mayúsculas de minúsculas. Al borrar el texto de búsqueda, vuelven a mostrarse todos los To-Dos que permite el filtro de estado activo.
  - **CA06:** Si hay una búsqueda por título y un filtro de estado activos, solo se muestran los To-Dos que cumplen ambas condiciones.
  - **CA07:** Si el filtro, la búsqueda o su combinación no encuentran coincidencias, la vista muestra un mensaje de lista vacía.
  - **CA08:** Aplicar, cambiar o limpiar un filtro o una búsqueda conserva los registros guardados en SQLite. La lista solo muestra To-Dos del usuario autenticado.

- **Evidencias:** `tests/test_app.py` comprueba la gestión y el aislamiento entre cuentas. `tests/app.test.js` verifica la búsqueda parcial sin distinguir mayúsculas, su combinación con el estado, el aviso sin coincidencias y la recuperación de la lista al limpiar el texto. En Chromium se comprobó que los datos guardados no cambiaron.

<a name="hu28"></a>

#### HU28 — Filtrar To-Dos por estado

- **Issue:** [Issue #36](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/36)
- **Descripción:** El usuario elige entre todas las notas, las pendientes o las completadas. Este filtro actúa sobre la misma lista de HU27 y puede combinarse con la búsqueda.
- **Estado:** Absorbida por `HU27`. El filtro por estado está implementado.
- **Trazabilidad:** El filtro por estado se recoge en `HU27-CA04`. El resultado vacío y la conservación y el aislamiento de los datos se recogen en `HU27-CA07` y `HU27-CA08`. La estimación se registra en `HU27`.

<a name="hu29"></a>

#### HU29 — Buscar To-Dos por título

- **Issue:** [Issue #37](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/37)
- **Descripción:** El usuario localiza notas por parte del título, sin distinguir mayúsculas. Al limpiar el texto se mantiene el filtro de estado de HU27.
- **Estado:** Absorbida por `HU27`. La búsqueda por título y su combinación con el filtro de estado están implementadas y verificadas.
- **Trazabilidad:** La búsqueda parcial y su combinación con el filtro de estado se recogen en `HU27-CA05` y `HU27-CA06`. El resultado vacío y la conservación y el aislamiento de los datos se recogen en `HU27-CA07` y `HU27-CA08`. La estimación se incluye en `HU27`.

<a name="hu30"></a>

#### HU30 — Navegación completa mediante teclado

- **Issue:** [Issue #38](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/38)

- **Estado:** Preparada (Abierta)

- **Historia:** Como usuario, quiero acceder y manejar las funciones principales mediante el teclado para poder usar el planificador con autonomía sin depender del ratón.

- **Descripción:** Incluye el recorrido lógico mediante teclado y foco visible en las pantallas principales: menú lateral, autenticación (`HU20`, `HU21`), gestión de asignaturas (`HU01`), actividades (`HU04`), lista de To-Dos (`HU27`) y calendario semanal (`HU07`).

- **Valor y prioridad:** Alto. Elimina una barrera crítica de acceso para usuarios que operan sin ratón; prioridad alta de accesibilidad.

- **Estimación:** 2 días (orientativa; revisión de orden de tabulación, gestión de foco en modales y pruebas manuales sin ratón).

- **Criterios de aceptación:**
  - **CA01:** Todos los controles interactivos de las vistas principales pueden recorrerse en orden lógico mediante `Tab` y `Mayús+Tab` y activarse con `Intro` o `Espacio`.
  - **CA02:** El indicador de foco es claramente visible en todo momento y no queda atrapado en menús, diálogos ni controles personalizados (devolviendo el foco al cerrar modales).
  - **CA03:** El usuario puede completar sin ratón los flujos principales de crear una tarea/asignatura y consultar el calendario semanal.

- **Evidencias:** Pendiente de implementación y verificación manual mediante navegación exclusiva por teclado.

<a name="hu31"></a>

#### HU31 — Etiquetas accesibles para lectores de pantalla

[Volver al catálogo](#scrum2) · [Índice](#indice)

- **Issue:** [Issue #39](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/39)

- **Estado:** Preparada (Abierta)

- **Historia:** Como usuario, quiero que los controles y mensajes tengan nombres accesibles y una estructura semántica comprensible para poder utilizar el planificador mediante un lector de pantalla.

- **Descripción:** Incluye la incorporación de etiquetas asociadas, jerarquía de encabezados, regiones ARIA de navegación y anuncios de estado en las vistas principales (acceso, asignaturas, tareas, To-Dos y calendario), sin alterar la lógica de negocio.

- **Valor y prioridad:** Alto. Permite comprender y operar la interfaz a personas que dependen de tecnología asistiva; prioridad alta de accesibilidad.

- **Estimación:** 2 días (orientativa; auditoría semántica HTML/ARIA y comprobación con lector de pantalla).

- **Criterios de aceptación:**
  - **CA01:** Todos los campos de formulario (registro, inicio de sesión, asignaturas, actividades y To-Dos) cuentan con etiquetas accesibles inequívocas asociadas (`label` o `aria-label`).
  - **CA02:** Las vistas presentan encabezados jerarquizados (`h1`–`h3`), regiones de navegación identificables y nombres descriptivos en los botones compuestos únicamente por iconos.
  - **CA03:** Los cambios relevantes de estado o confirmación se comunican de forma perceptible al lector de pantalla (`aria-live` o equivalente).

- **Evidencias:** Pendiente de implementación y comprobación con lector de pantalla.

<a name="hu32"></a>

#### HU32 — Modo de alto contraste

- **Issue:** [Issue #40](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/40)

- **Estado:** Preparada (Abierta)

- **Historia:** Como usuario, quiero activar un modo de alto contraste para distinguir con claridad todos los textos, bordes y controles de la interfaz.

- **Descripción:** Incluye un selector accesible de modo de alto contraste aplicado a las vistas principales, formularios y calendario, conservando la preferencia en el navegador (`localStorage`) y coexistiendo con los temas claro y oscuro de `HU40`.

- **Valor y prioridad:** Medio. Mejora la legibilidad para baja visión sin modificar la lógica del planificador; prioridad media.

- **Estimación:** 1 día (orientativa; paleta de alto contraste, selector persistente y comprobación de ratios WCAG AA).

- **Criterios de aceptación:**
  - **CA01:** El usuario puede activar y desactivar el modo de alto contraste desde la interfaz sin recargar la página, conservándose la elección en el navegador entre sesiones.
  - **CA02:** Textos, bordes de tarjetas, iconos informativos y controles interactivos cumplen como mínimo el contraste exigido por WCAG AA frente a su fondo.
  - **CA03:** Ninguna información o estado se comunica exclusivamente mediante color (se acompaña de texto, iconos o bordes diferenciados) y el modo coexiste sin conflictos con `HU40`.

- **Evidencias:** Pendiente de implementación y revisión visual de contraste.

<a name="hu33"></a>

#### HU33 — Adaptación a texto ampliado

- **Issue:** [Issue #41](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/41)

- **Estado:** Preparada (Abierta)

- **Historia:** Como usuario, quiero poder ampliar el texto o el zoom del navegador sin perder información ni funciones para leer cómodamente el horario y las tareas.

- **Descripción:** Incluye el ajuste responsivo de contenedores, formularios, listas y calendario semanal (`HU07`) para soportar ampliación hasta el 200 % sin recortes ni solapamientos.

- **Valor y prioridad:** Medio. Evita pérdida de contenido o controles inaccesibles al aumentar el tamaño de fuente; prioridad media.

- **Estimación:** 2 días (orientativa; ajustes CSS adaptables y pruebas manuales al 200 % de zoom).

- **Criterios de aceptación:**
  - **CA01:** Con el zoom del navegador al 200 %, todos los textos, etiquetas y botones principales siguen siendo legibles y operables.
  - **CA02:** No se recortan nombres de asignaturas, horas ni acciones esenciales sin ofrecer visibilidad completa o alternativa accesible.
  - **CA03:** Formularios, tarjetas y calendario semanal se redistribuyen sin superposiciones ni desplazamiento horizontal bloqueante en anchuras reducidas.

- **Evidencias:** Pendiente de implementación y verificación manual al 200 % de zoom.

<a name="hu34"></a>

#### HU34 — Preferencia de movimiento reducido

- **Issue:** [Issue #42](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/42)

- **Estado:** Preparada (Abierta)

- **Historia:** Como usuario, quiero que la interfaz reduzca los movimientos y transiciones visuales cuando así lo tenga configurado para utilizarla sin distracciones ni molestias.

- **Descripción:** Incluye la detección de la preferencia del sistema operativo (`prefers-reduced-motion: reduce`) en las hojas de estilo de la aplicación para desactivar animaciones decorativas y transiciones no esenciales.

- **Valor y prioridad:** Medio. Reduce barreras visuales para usuarios sensibles al movimiento con un cambio acotado en estilos; prioridad media.

- **Estimación:** 1 día (orientativa; reglas CSS de movimiento reducido y comprobación en navegación).

- **Criterios de aceptación:**
  - **CA01:** Cuando el sistema operativo tiene activada la preferencia de movimiento reducido, las animaciones decorativas y transiciones no esenciales se desactivan o reducen al mínimo.
  - **CA02:** Si el usuario cambia la preferencia en su sistema, la interfaz actualiza su comportamiento sin requerir cambios en sus datos.
  - **CA03:** Todas las vistas, modales y acciones siguen funcionando completamente sin depender de animaciones.

- **Evidencias:** Pendiente de implementación.

<a name="hu35"></a>

#### HU35 — Errores de formularios comprensibles y accesibles

- **Issue:** [Issue #43](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/43)

- **Estado:** Preparada (Abierta)

- **Historia:** Como usuario, quiero recibir mensajes claros y accesibles cuando introduzco datos incorrectos en un formulario para saber cómo corregirlos sin perder lo escrito.

- **Descripción:** Incluye la validación comprensible y vinculación accesible de mensajes de error en los formularios principales (registro, inicio de sesión, asignaturas, horarios, tareas/exámenes y To-Dos).

- **Valor y prioridad:** Alto. Evita bloqueos ante fallos de entrada de datos y mejora la usabilidad general y con tecnologías asistivas; prioridad alta.

- **Estimación:** 2 días (orientativa; mensajes asociados por campo, conservación de datos válidos y pruebas de validación).

- **Criterios de aceptación:**
  - **CA01:** Cada campo con datos inválidos muestra un mensaje claro junto al campo indicando el motivo del error y cómo corregirlo, sin depender únicamente del color.
  - **CA02:** El mensaje de error está programáticamente asociado al campo correspondiente (`aria-describedby` / `aria-invalid`) para su lectura por tecnologías asistivas.
  - **CA03:** Tras un error de validación en cliente o servidor, se conservan los datos válidos ya introducidos en el formulario para no obligar a reescribirlos.

- **Evidencias:** Pendiente de implementación.
  
<a name="hu36"></a>

#### HU36 — Exportación del calendario a archivo ICS

- **Issue:** [Issue #44](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/44).

- **Estado:** Preparada (Abierta).

- **Historia:** Como usuario, quiero descargar mi planificación en formato ICS para consultarla en mi aplicación de calendario habitual.

- **Descripción:** Incluye la exportación unidireccional de las sesiones de estudio programadas en el período seleccionado a un archivo estándar `.ics`, sin sincronización bidireccional ni edición externa.

- **Valor y prioridad:** Medio. Facilita consultar el horario desde calendarios externos (Google Calendar, Apple Calendar, Outlook) sin duplicar la planificación; prioridad media.

- **Estimación:** 2 días (orientativa; serialización iCalendar, selección de período, descarga y prueba de importación).

- **Criterios de aceptación:**
  - **CA01:** El usuario puede descargar un archivo `.ics` válido con las sesiones de estudio de su plan para el período seleccionado.
  - **CA02:** Cada evento exportado incluye título de asignatura/actividad, fecha, hora de inicio y hora de fin con zona horaria consistente.
  - **CA03:** El archivo generado puede importarse sin errores en aplicaciones compatibles con el estándar ICS y contiene únicamente datos del usuario autenticado (generando un calendario vacío válido si no hay sesiones).

- **Evidencias:** Pendiente de implementación.

<a name="hu37"></a>

#### HU37 — Exportación de datos personales

[Volver al catálogo](#scrum2) · [Índice](#indice)

- **Issue:** [Issue #45](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/45)

- **Estado:** Preparada (Abierta)

- **Historia:** Como usuario, quiero descargar mis asignaturas, tareas, exámenes y sesiones en un archivo estructurado para conservar una copia de mis datos.

- **Descripción:** Incluye la exportación y descarga de los registros propios del usuario en formato JSON estructurado y versionado (asignaturas, clases, actividades académicas, To-Dos y sesiones disponibles). No incluye importación ni restauración automática.

- **Valor y prioridad:** Medio. Garantiza portabilidad y control del usuario sobre su información académica; prioridad media.

- **Estimación:** 2 días (orientativa; recopilación de entidades relacionadas, serialización JSON y verificación de privacidad).

- **Criterios de aceptación:**
  - **CA01:** El usuario autenticado puede descargar un archivo JSON con sus propias asignaturas, clases, actividades, To-Dos y sesiones registradas.
  - **CA02:** El archivo sigue una estructura documentada con fechas y estados consistentes, generando colecciones vacías válidas cuando el usuario no tiene registros.
  - **CA03:** La exportación excluye cualquier dato de otros usuarios así como contraseñas, hashes o tokens internos.

- **Evidencias:** Pendiente de implementación.

<a name="hu38"></a>

#### HU38 — Deshacer eliminación de una tarea rápida

- **Issue:** [Issue #46](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/46).

- **Estado:** Preparada (Abierta).

- **Historia:** Como usuario, quiero deshacer inmediatamente la eliminación accidental de un To-Do para recuperar una tarea borrada por error.

- **Descripción:** Incluye un mecanismo temporal de recuperación tras eliminar un elemento en la lista rápida de To-Dos (`HU27`), sin implementar una papelera general para el resto de entidades del sistema.

- **Valor y prioridad:** Medio. Evita la pérdida accidental de notas rápidas mediante una acción reversible sencilla; prioridad media-baja en el catálogo. En la issue figuraba prioridad media.

- **Estimación:** 2 días (orientativa; ventana temporal de reversión, restauración en SQLite y pruebas de concurrencia/permisos).

- **Criterios de aceptación:**
  - **CA01:** Al eliminar un To-Do, se muestra un aviso visible con la opción «Deshacer» durante al menos 10 segundos.
  - **CA02:** Si el usuario pulsa «Deshacer» dentro del plazo, el To-Do se restaura en SQLite con su título y estado (`pendiente` o `completada`) previos; si expira el plazo, la eliminación queda definitiva.
  - **CA03:** Solo pueden restaurarse To-Dos pertenecientes al usuario autenticado, gestionando correctamente múltiples borrados seguidos o recargas de página.

- **Evidencias:** Pendiente de implementación.

<a name="hu39"></a>

#### HU39 — Confirmación antes de descartar cambios

- **Issue:** [Issue #47](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/47).

- **Estado:** Preparada (Abierta).

- **Historia:** Como usuario, quiero recibir un aviso antes de salir de un formulario con cambios sin guardar para no perder accidentalmente mi trabajo.

- **Descripción:** Incluye la detección de modificaciones pendientes en los formularios principales de creación y edición (asignaturas `HU01`, actividades `HU04` y clases `HU05`), sin implementar autoguardado automático.

- **Valor y prioridad:** Medio. Previene pérdidas accidentales de datos al editar formularios; prioridad media-baja en el catálogo. En la issue figuraba prioridad media.

- **Estimación:** 1 día (orientativa; seguimiento de estado modificado en formularios y diálogo reutilizable de confirmación).

- **Criterios de aceptación:**
  - **CA01:** Si el usuario modifica algún campo de un formulario y trata de cancelarlo o cambiar de sección en la aplicación, se muestra un diálogo de confirmación antes de descartar los datos.
  - **CA02:** El usuario puede optar por seguir editando (conservando todos los valores introducidos) o confirmar el descarte para salir.
  - **CA03:** Cuando no existen cambios sin guardar o tras guardar correctamente el formulario, no se muestra ningún aviso innecesario.

- **Evidencias:** Pendiente de implementación.

<a name="hu40"></a>

#### HU40 — Elegir entre modo claro y oscuro

- **Issue:** [Issue #50](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/50).

- **Estado:** Terminada (Cerrada en GitHub como `completed` y verificada).

- **Historia:** Como usuario, quiero alternar entre un tema claro y uno oscuro para utilizar el planificador cómodamente en distintas condiciones de iluminación.

- **Descripción:** Incluye un control accesible en el menú lateral para cambiar instantáneamente entre tema claro y oscuro en todas las vistas principales, formularios, calendario y pantallas de acceso, conservando la preferencia en `localStorage` del navegador.

- **Valor y prioridad:** Medio. Mejora el confort visual y la personalización de la interfaz sin alterar la lógica del planificador. Prioridad media según la issue #50.

- **Estimación:** 1 día (orientativa; variables de color CSS, control accesible y persistencia en navegador).

- **Criterios de aceptación:**
  - **CA01:** Existe un botón accesible en la navegación que permite alternar entre modo claro y oscuro sin recargar la página, anunciando su estado.
  - **CA02:** La preferencia seleccionada se conserva en `localStorage` al navegar y al volver a abrir la aplicación en el mismo navegador (respetando la preferencia del sistema si no hay elección previa).
  - **CA03:** Todos los textos, formularios, tarjetas, calendario y pantallas de inicio de sesión/registro mantienen legibilidad y contraste adecuados en ambos temas.

- **Evidencias:** Implementado en `main` (`templates/index.html`, `static/style.css`, `static/app.js`) y verificado mediante pruebas frontend y revisión visual en navegador.

<a name="hu41"></a>

#### HU41 — Aprovechar el ancho disponible del panel principal

- **Issue:** [Issue #51](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/51).

- **Estado:** Terminada. Distribución de las métricas de Inicio verificada en móvil, tableta y escritorio.

- **Historia:** Como usuario, quiero que el panel principal aproveche el espacio libre a la derecha del menú lateral para consultar las métricas, calendario y herramientas sin grandes franjas vacías.

- **Descripción:** Incluye el ajuste de diseño fluido y rejillas adaptables en el área principal a la derecha de la barra lateral (panel *Inicio*, calendario, listas y formularios) para escritorio, tableta y móvil, sin modificar la lógica de datos ni el ancho fijo de la barra lateral en escritorio.

- **Valor y prioridad:** Medio-alto. Aprovecha el espacio útil en pantalla y mejora la lectura de tarjetas y columnas del calendario semanal. Prioridad media-alta según la issue #51.

- **Estimación:** 0,5 días (orientativa; reglas CSS de rejilla fluida y comprobación en distintos anchos de ventana).

- **Criterios de aceptación:**
  - **CA01:** En pantallas de escritorio, el contenido principal ocupa el ancho disponible a la derecha del menú lateral con márgenes uniformes y sin límites artificiales estrechos.
  - **CA02:** Las cuatro tarjetas de métricas de Inicio se distribuyen sin solapamientos ni recortes en una columna en móvil, dos desde 768 px y cuatro desde 1450 px.
  - **CA03:** El diseño mantiene coherencia visual tanto en modo claro como en modo oscuro (`HU40`) y conserva la barra lateral fija en escritorio
- **Evidencias:** El 14/12/2026 se comprobó en Chromium 158, en claro y oscuro, que las métricas ocupan una columna a 375 y 430 px, dos a 768 y 1366 px y cuatro a 1920 px, sin solapamientos ni desbordamiento horizontal. La barra lateral permanece fija en escritorio. `tests/test_dashboard_layout.py` cubre el intervalo de 768 a 1023 px.

<a name="hu42"></a>

#### HU42 — Generar y visualizar el horario semanal de estudio automático

- **Issue:** [Issue #52](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/52).

- **Estado:** Absorbida (Cerrada como duplicada de [HU06](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/6), [HU07](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/7) y [HU11](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/11)).

- **Historia:** Como usuario, quiero generar y visualizar mi horario semanal automático respetando descansos y horas de inicio y fin.

- **Descripción:** Historia duplicada cuyo alcance ya está cubierto íntegramente por `HU06` (generación automática), `HU07` (calendario semanal con horas de inicio y fin absorbidas de `HU09`) y `HU11` (descansos entre sesiones). No se estima ni desarrolla por separado.

- **Evidencias:** Consolidada en `HU06` (`#6`), `HU07` (`#7`) y `HU11` (`#11`).

<a name="hu43"></a>

#### HU43 — Recuperación segura de contraseña

[Volver al catálogo](#scrum2) · [Índice](#indice)

- **Issue:** [Issue #53](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/53).

- **Estado:** Preparada (Abierta — pendiente de definir proveedor SMTP e implementar)

- **Historia:** Como usuario, quiero solicitar un enlace temporal de un solo uso por correo electrónico cuando olvide mi contraseña para establecer una nueva y recuperar el acceso sin perder mis datos.

- **Descripción:** Incluye el flujo completo de restablecimiento desde la pantalla de inicio de sesión (`HU21`): solicitud por correo sin revelar existencia de cuenta, envío de enlace con token criptográfico seguro de un solo uso y caducidad de 30 minutos, formulario de nueva contraseña con hash seguro e invalidación de sesiones previas.

- **Valor y prioridad:** Alto. Evita la pérdida permanente de acceso a cuentas con datos académicos guardados; prioridad alta tras las funciones centrales.

- **Estimación:** 3 días (orientativa; gestión de tokens con caducidad, integración SMTP, limitación de frecuencia y pruebas de seguridad).

- **Criterios de aceptación:**
  - **CA01:** Desde el inicio de sesión (`¿Has olvidado tu contraseña?`), el usuario puede introducir un correo válido y recibe siempre una respuesta genérica sin revelar si la cuenta existe.
  - **CA02:** Si el correo está registrado, se envía un enlace con token aleatorio seguro (almacenado mediante hash en servidor) que caduca a los 30 minutos y queda invalidado tras un único uso.
  - **CA03:** Al establecer una contraseña válida y confirmarla, se actualiza su hash en SQLite, se invalidan sesiones anteriores, deja de funcionar la contraseña antigua y se conservan intactos todos los datos académicos de la cuenta (rechazando tokens caducados, alterados o reutilizados).

- **Evidencias:** Pendiente de configuración de proveedor de correo e implementación.

<a name="hu44"></a>

#### HU44 — Resolver retos diarios de ajedrez para activar la mente

- **Issue:** [Issue #54](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/54)

- **Estado:** Terminada (Cerrada en GitHub como `completed` y verificada)

- **Historia:** Como usuario, quiero resolver una serie diaria de ejercicios de táctica de ajedrez (mate en una jugada) desde la sección de juegos mentales para activar mi concentración antes de estudiar.

- **Descripción:** Incluye la presentación de 5 retos diarios de mate en una jugada dentro de la sección *Juegos mentales* (`#ajedrez`), obtenidos desde Flask mediante Chess Puzzle API (dataset Lichess) con caché diaria en memoria y cinco puzzles locales de reserva si el servicio externo falla o devuelve datos incompletos. Incluye tablero `8x8`, validación de jugadas en el servidor (`/api/ajedrez/comprobar`) sin exponer soluciones al cliente, pistas, reinicio por ejercicio y progreso diario (`0/5` a `5/5`) persistido en `localStorage` por usuario y fecha (`studyplan:chess-daily:api:v1`).

- **Valor y prioridad:** Bajo-medio. Herramienta opcional de activación cognitiva integrada en la aplicación.

- **Estimación:** 2 días (orientativa; tablero interactivo `8x8`, endpoints backend con caché/reserva local, progreso diario y pruebas).

- **Criterios de aceptación:**
  - **CA01:** Dentro de la pestaña *Juegos mentales*, el usuario visualiza un tablero `8x8` con los 5 retos diarios de mate en una jugada y el marcador de progreso (`0/5` a `5/5`), cargándose los datos correctamente sin requerir peticiones extra al iniciar la sesión en *Inicio*.
  - **CA02:** El usuario puede seleccionar pieza y casilla de destino, validándose la jugada en el servidor sin exponer las soluciones en el navegador; una jugada correcta muestra su notación/explicación y una incorrecta permite reintentar.
  - **CA03:** El usuario dispone de botón «Pista» y botón «Reintentar» (que reinicia solo el ejercicio seleccionado descontándolo hasta volver a resolverlo), guardándose el avance en `localStorage` por usuario y fecha local, y funcionando mediante 5 puzzles locales de respaldo si falla la API externa.

- **Evidencias:** Implementado en `main` (`backend/juegos.py`, `templates/index.html`, `static/daily-chess.js`, `static/style.css`) y verificado mediante `tests/test_chess_api.py` y `tests/daily-chess.test.js`. La comprobación en vivo del proveedor externo queda aparte.

<a name="hu45"></a>

#### HU45 — Resolver reto diario de Sudoku

- **Issue:** [Issue #56](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/56) (implementado en `main` el 23/11/2026)

- **Estado:** Terminada. Issue cerrada como completada tras verificar sus criterios.

- **Historia:** Como usuario, quiero resolver un Sudoku diario desde la sección de juegos mentales para ejercitar el razonamiento lógico en mis descansos de estudio.

- **Descripción:** Incluye una tarjeta interactiva de Sudoku `9x9` dentro de *Juegos mentales*, generada de forma determinista por fecha en Flask (`GET /api/juegos/sudoku/diario`, eliminando 45 celdas sin enviar la solución al cliente), validación de solución en el servidor (`POST /api/juegos/sudoku/comprobar`, respetando pistas inmutables y reglas de filas, columnas y bloques `3x3`) y guardado de progreso en `localStorage` por usuario y fecha.

- **Valor y prioridad:** Bajo. Complemento opcional de descanso cognitivo sin dependencias de APIs externas.

- **Estimación:** 1,5 días (orientativa; generador determinista SHA-256, validación de reglas en servidor, tablero interactivo y persistencia local).

- **Criterios de aceptación:**
  - **CA01:** El usuario accede desde *Juegos mentales* al Sudoku correspondiente a la fecha actual con las celdas iniciales bloqueadas como pistas inmutables.
  - **CA02:** Al comprobar el tablero, el servidor valida formato, respeto a las pistas iniciales y cumplimiento de las reglas de filas, columnas y subcuadrículas `3x3` (admitiendo cualquier solución válida).
  - **CA03:** El avance del tablero se conserva en `localStorage` separado por usuario y fecha sin alterar los datos académicos de la cuenta.

- **Evidencias:** Implementado en `main` (`backend/juegos.py`, `templates/index.html`, `static/mini-games.js`, `static/style.css`) con pruebas en `tests/test_mini_games.py` y `tests/mini-games.test.js`.

<a name="hu46"></a>

#### HU46 — Jugar partida de 2048 en descansos

- **Issue:** [Issue #57](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/57) (implementado en `main` el 23/11/2026)

- **Estado:** Terminada. Issue cerrada como completada y tarjeta en Done.

- **Historia:** Como usuario, quiero jugar partidas rápidas de 2048 desde la sección de juegos mentales para despejar la mente entre bloques de estudio.

- **Descripción:** Incluye un tablero `4x4` de 2048 dentro de *Juegos mentales* implementado con Web APIs estándar del navegador, soporte para teclado y controles táctiles, reglas expuestas desde `GET /api/juegos/configuracion`, reinicio de partida y persistencia del estado y puntuación máxima en `localStorage` por usuario.

- **Valor y prioridad:** Bajo. Minijuego ligero ejecutado en cliente sin impacto en el motor de planificación.

- **Estimación:** 1 día (orientativa; lógica de desplazamiento/fusión de fichas, controles y persistencia local por usuario).

- **Criterios de aceptación:**
  - **CA01:** El usuario puede desplazar fichas en las cuatro direcciones mediante teclado o flechas táctiles, fusionándose cada ficha como máximo una vez por movimiento y apareciendo nuevas fichas (`2` o `4`) en casillas libres.
  - **CA02:** El marcador actualiza la puntuación actual y conserva la mejor puntuación y el estado de la partida en `localStorage` por usuario.
  - **CA03:** El usuario puede iniciar una nueva partida en cualquier momento y la interfaz se adapta correctamente a escritorio y móvil.

- **Evidencias:** Implementado en `main` (`backend/juegos.py`, `templates/index.html`, `static/mini-games.js`, `static/style.css`) con pruebas en `tests/test_mini_games.py` y `tests/mini-games.test.js`. Chromium 158 sobre `bb736c4`. Tablero, controles táctiles y teclado, fusión, persistencia, reinicio y récord comprobados en tamaños de móvil, tableta y escritorio.

<a name="hu47"></a>

#### HU47 — Jugar reto de memoria secuencial (Simon)

- **Issue:** [Issue #58](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/58) (implementado en `main` el 23/11/2026)

- **Estado:** Terminada. Issue cerrada como completada tras verificar sus criterios.

- **Historia:** Como usuario, quiero entrenar mi memoria a corto plazo mediante secuencias progresivas de colores (Simon) en la sección de juegos mentales.

- **Descripción:** Incluye un tablero interactivo de cuatro colores dentro de *Juegos mentales* que reproduce secuencias crecientes, verifica las pulsaciones del usuario, permite reiniciar ante fallo y conserva la ronda máxima alcanzada en `localStorage` por usuario.

- **Valor y prioridad:** Bajo. Minijuego opcional de memoria ejecutado en navegador sin servicios externos.

- **Estimación:** 1 día (orientativa; generación y reproducción temporizada de secuencias, validación de entrada y récord local).

- **Criterios de aceptación:**
  - **CA01:** Al iniciar el juego, la interfaz reproduce visualmente una secuencia de colores que incrementa en un paso cada vez que el usuario la repite correctamente.
  - **CA02:** Si el usuario pulsa un color incorrecto, se informa del fallo y se permite iniciar un nuevo intento conservando el récord alcanzado.
  - **CA03:** La mejor ronda alcanzada se guarda en `localStorage` asociada al usuario autenticado.

- **Evidencias:** Implementado en `main` (`backend/juegos.py`, `templates/index.html`, `static/mini-games.js`, `static/style.css`) con pruebas en `tests/test_mini_games.py` y `tests/mini-games.test.js`.

<a name="hu48"></a>

#### HU48 — Ranking privado de horas reales de estudio con amigos

- **Issue:** [Issue #55](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/55)

- **Estado:** Propuesta (Abierta — pendiente de dividir en historias atómicas antes de planificar en sprint)

- **Historia:** Como usuario, quiero conectar con amigos aprobados y consultar un ranking privado de nuestras horas reales de estudio para comparar nuestro avance y motivarnos respetando la privacidad de cada cuenta.

- **Descripción:** Incluye tres capacidades diferenciadas pendientes de subdividir antes de su desarrollo: (1) gestión de solicitudes de amistad entre usuarios registrados, (2) registro en SQLite de sesiones reales de estudio cronometradas con control de pausas (sin contar horas meramente planificadas en `HU06`/`HU07`), y (3) clasificación privada semanal, mensual y acumulada únicamente entre amistades aceptadas que otorguen consentimiento explícito de visibilidad.

- **Valor y prioridad:** Bajo-medio. Funcionalidad social opcional de motivación; prioridad baja frente al cierre y estabilización del núcleo académico.

- **Estimación:** 5 días (orientativa global; requiere descomponerse en tres historias independientes antes de comprometer en sprint: gestión de amistades, cronómetro real de estudio y ranking privado).

- **Criterios de aceptación:**
  - **CA01:** Un usuario autenticado puede enviar, aceptar o rechazar solicitudes de amistad, y solo los usuarios con amistad aceptada y consentimiento activo aparecen en el ranking privado.
  - **CA02:** El tiempo contabilizado en el ranking procede exclusivamente de sesiones reales finalizadas en SQLite, descontando los intervalos en pausa y excluyendo las horas planificadas no ejecutadas.
  - **CA03:** La clasificación calcula correctamente los totales semanal, mensual y acumulado en el servidor (resolviendo empates de forma determinista y mostrando estado vacío si no hay amigos o datos), y retira inmediatamente la visibilidad de un usuario si revoca su consentimiento o elimina la amistad.

- **Evidencias:** Pendiente de descomposición e implementación (no se ha modificado la aplicación).

[Volver al índice](#indice)

<a name="scrum3"></a>

### 2.3. Sprint Reviews

#### Sprint 1 - Diseño y Definición del Backlog. Historias de usuario.

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-1)

**Referencia de cierre reconstruida.** El historial de `main` al 02/10/2026 corresponde al commit [`6b052b8`](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/6b052b8). Las [issues #1–#20](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues?q=is%3Aissue+created%3A2026-09-18..2026-10-02) documentan el Product Backlog inicial.

* **Logros alcanzados:** Se cumplió el objetivo de planificación inicial del proyecto junto con la elaboración de Historias de usuario y un tablero de workflow. También se empezó a usar GitHub para el control de versiones y la documentación. Se consiguió en su totalidad las metas que se propusieron al principio del sprint .
* **Problemas encontrados:** Al ser la primera vez que se trabaja de este modo, el ritmo inicial fue lento y no se realizó desarrollo de código en este sprint. En concreto, fue difícil manejar las distintas funcionalidades que ofrece GitHub y a la hora de hacer las historias de usuario, hubo algunos problemas en cuanto a decidir si se estaba redactando realmente una historia de usuario, la existencia de algunas dependencias entre algunas de ellas, y que algunas contenían esencialmente la misma funcionalidad que otras o parte de ella. 
* **Próximos pasos:** ya se discutirá en el próximo Sprint planning, pero en el siguiente Sprint se quiere empezar ya a desarrollar el código de la aplicación web.

Una demostración y explicación mas detallada sobre lo logrado en este sprint:

##### Product Backlog e Historias de Usuario (Issues)
Las Historias de Usuario fueron redactadas utilizando la plantilla estándar: *"Como [rol], quiero [acción], para [beneficio]"* y estructuradas según los criterios INVEST (Independientes, Negociables, Valiosas, Estimables, Pequeñas y Verificables). En ellas se incluye además:
* Título descriptivo y código de identificación.
* Criterios de aceptación iniciales.
* Priorización dentro del backlog.

Por ejemplo:  
"Como usuario, quiero añadir, editar y eliminar **asignaturas** para indicar qué materias tengo que estudiar."

**Valor:** Muy alto
**Estimación:** 1 día

###### Criterios de aceptación
- Se pueden añadir asignaturas.
- Se pueden editar asignaturas existentes.
- Se pueden eliminar asignaturas.

##### Tablero de Flujo de Trabajo (Workflow)
Se habilitó la tabla de estado para la gestión del flujo de trabajo, permitiendo mover libremente las tareas e historias de usuario entre las distintas columnas según su estado de avance:
<img width="1221" height="688" alt="Tablero de GitHub Projects en el Sprint 1" src="https://github.com/user-attachments/assets/35c30d4c-e023-4ba5-adba-82e2171d5bc8" />

#### Sprint 2 — Selección de tecnologías y diseño inicial

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-2)

**Referencia de cierre reconstruida.** El historial de `main` al 20/10/2026 corresponde al commit [`a61cbc3`](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/a61cbc3).

* **Logros alcanzados:** se completaron las historias de usuario HU20(registro), HU21(inicio de sesión) y HU27(lista de to-dos) mientras que la HU23(apartado por asignatura) y la HU01(gestión de asignaturas) siguen en progreso, teniendo ya su pestaña dentro de la aplicación web. 
* **Problemas encontrados:** se han elegido tecnologías y la dinámica de frontend y backend con las que no tenía experiencia ningún participante del equipo, por lo que el desarrollo inicial de la aplicación junto con su servidor y base de datos fue costoso y acabó necesitando la ayuda de la inteligencia artificial generativa. Por ello se acabó infraestimando el tiempo requerido para realizar cada una de las historias de usuario.
* **Próximos pasos:** se quieren seguir implementando más funcionalidades en forma de historias de usuario y refinar el código ya hecho una vez se tenga mejor entendimiento de este y de las tecnologías empleadas.

**Demostración de cómo se ve el proyecto tras este Sprint**  
- Inicio de sesión:  
<img width="768" height="786" alt="login" src="https://github.com/user-attachments/assets/5b9a2ae2-3fd5-4683-9e6c-2be7d10643f9" />  

- Menú principal:  
<img width="768" height="500" alt="home" src="https://github.com/user-attachments/assets/68189f7b-7ee4-45e0-9e50-6cfb5854b61b" />  

- Lista de to-dos:  
<img width="768" height="500" alt="to do" src="https://github.com/user-attachments/assets/234da83d-5e24-4425-924a-1e649a41ae6f" />

#### Sprint 3 — Pruebas unitarias y nuevas funcionalidades

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-3)

**Referencia de cierre reconstruida.** El historial de `main` al 03/11/2026 corresponde al commit [`c3c8539`](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c3c8539).

* **Logros alcanzados:** se completaron tanto las historias de usuarios escogidas para el Sprint Backlog (HU01 y HU23) como las pruebas unitarias para front y backend. También se completó la documentación de los anteriores Sprint que hacía falta mejorar (el Sprint review y Sprint retrospective) y se comentó exhaustivamente cada parte de código para su mejor entendimiento entre en equipo, facilidad de saber la funcionalidad de cada parte en caso de error o querer hacer cambios, y mejor uso de la IA para ayudar a desarrollar el proyecto.  
* **Problemas encontrados:** primera vez trabajando con pruebas unitarias, lo que requirió investigación sobre cómo realizarlos y aplicarlos en nuestro código. La gran cantidad de estas pruebas hizo que no se pudiera avanzar demasiado en el desarrollo de más funcionalidades para la aplicación, y aunque esto se tuvo en cuenta durante el Sprint planning para elegir un Sprint backlog reducido, resultará en comenzar a trabajar en funcionalidades que creemos esenciales como el manejo de horarios en Sprints futuros.  
* **Próximos pasos:** como se dijo en el anterior apartado, se quiere empezar ya a implementar funcionalidades relacionadas con la creación de un horario y planificación de estudios sobre este. Después de lo hecho en este Sprint, se quiere seguir trabajando con el TDD, desarrollando pruebas antes si quiera de escribir el código de estas funciones.  

###### Tecnologías elegidas para las pruebas unitarias
Al haber cómo principales lenguajes python (para el backend) y javascript (para el frontend), hemos decidido, también siguiendo los enlaces propuesto por el profesor, usar para las pruebas unitest y jest respectivamente. Para las demás tecnología que manejan el frontend (css y HTML), hemos decidido que no es necesario hacer estas pruebas unitarias, pues se encargan de un apartado más gráfico y estilístico que se puede ver al usar la aplicación web.
El conjunto de test creados durante este Sprint junto con un documento que ayuda a su ejecución se encuentran en las siguientes partes del proyecto:
- `tests/test_app.py`: batería provisional de pruebas para el backend usando unitest.
- `tests/app.test.js`:batería provisional de pruebas para el frontend usando node y jest.
- `tests/README.md`: instrucciones de ejecución y limitaciones.

###### Proyecto visible tras este Sprint
Durante este Sprint se han implementado las historias de usuario HU01 y HU23 sobre la gestión de asignaturas. Ahora en la aplicación web hay una pestaña donde se pueden añadir, editar y eliminar asignaturas. Además cada asignatura tiene su propio espacio donde se podrá gestionar individualmente.  

 - Gestión de distintas asignaturas
<img width="768" height="700" alt="asignaturas" src="https://github.com/user-attachments/assets/47c745db-b048-4df7-9502-6e4b5c972ee5" />

 - Apartado individual por asignatura
<img width="768" height="750" alt="as" src="https://github.com/user-attachments/assets/040c12ab-e831-4f7c-bf61-3399a3f7cd39" />

#### Sprint 4 — Gestión académica por asignatura, tareas, recordatorios y planificación horaria

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-4)

**Referencia de cierre reconstruida.** El historial de `main` al 17/11/2026 corresponde al commit [`bf8af39`](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/bf8af39).

**Contraste con la etiqueta del Sprint 4 (13/12).** En [`bf8af39`](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/tree/bf8af39a954acca71c25ebf6f1a7f66e44785265) están las rutas de tareas, clases, temario y recordatorios. El horario permite registrar clases y detectar solapamientos. La generación de sesiones y su vista semanal llegaron después, con el [motor](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/61843cd) y la [vista por días](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/2dc2443), ambos incluidos en `sprint-5`. Por eso HU05 cuenta en el Sprint 4 y HU07 en el 5. Al ejecutar las pruebas Python sobre la etiqueta del Sprint 4 se obtuvieron 111 éxitos y un fallo esperado de validación de To-Dos (112 casos).

- **Logros alcanzados:** Se logró avanzar de forma sólida e implementar satisfactoriamente tanto las historias centradas en la gestión académica y personalización como la gestión del horario de clases:
  - **HU04 (Gestión de tareas y entregas):** Implementada con creación, edición, borrado, tiempo estimado y validación de fechas límite (incluyendo la corrección de la incidencia #48 para impedir fechas anteriores al día actual).
  - **HU05 (Creación de un horario de clases):** Implementada correctamente en base de datos, backend, interfaz y pruebas unitarias, permitiendo registrar, editar y eliminar las franjas horarias de clases por día sin solapamientos.
  - **HU12 (Dificultad y prioridad de asignaturas):** Implementada en base de datos, API, interfaz de usuario y pruebas unitarias, con dificultad y prioridad en las asignaturas y un campo de prioridad en los To-Dos.
  - **HU19 (Recordatorios):** Implementada con visualización de próximos eventos y entregas en el panel principal de la aplicación.
  - **HU26 (Gestión del temario por asignatura):** Implementada dentro del espacio individual de cada materia, permitiendo añadir, editar y eliminar temas pendientes.
- **Historias pendientes / no completadas:** Quedó únicamente pendiente de implementación **HU07 (Calendario semanal)**, debido a que el ajuste de última hora para priorizar y cerrar correctamente el horario de clases consumió el margen restante del sprint.
- **Problemas encontrados:** Surgieron dificultades en la organización interna del proyecto, lo que redujo el tiempo efectivo disponible para completar la vista de calendario semanal tras finalizar el horario.
- **Próximos pasos:** Retomar en el siguiente Sprint la historia pendiente **HU07 (Calendario semanal)**, conectarla con el horario de clases ya implementado (**HU05**), la disponibilidad semanal (**HU02**) y el registro de exámenes (**HU03**), y preparar el terreno para el motor de generación automática del plan de estudio (**HU06**).

#### Sprint 5

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-5)

* **Logros alcanzados:** se consiguieron implementar distintas funcionalidades a la aplicación web a partir de lo planeado al principio del Sprint, incluyendo una que podría verse cómo una de gran importancia (generación de un plan de estudio), y adaptar algunas pasadas para que no hubiese problemas, todo cono sus respectivas pruebas unitarias. También se avanzó en la documentación, sobre todo en la resolución de problemas en las historias de usuario y el RTF propuesto por otro grupo:
  * **Revisión de antiguas HU implementadas:** se corrigieron algunos errores encontrados de algunas funcionalidades implementadas anteriormente para que funcionasen correctamente con las nuevas.
  * **HU06 / HU07 (Generación automática del plan y calendario semanal):** Implementado el selector visual de bloqueos horarios semanales, el reparto automático de horas según objetivos por asignatura, prioridad, dificultad y proximidad de exámenes/entregas, el cálculo de déficits de tiempo y la visualización del plan semanal en el panel de **Inicio** con persistencia en `localStorage` (se guarda tras salir de la aplicación).
  * **HU02 (Disponibilidad semanal):** Sigue pendiente la configuración de franjas recurrentes por día. Los bloqueos de esta versión corresponden a fechas concretas.
  * **HU12 / HU13 (Dificultad, prioridad y horas deseadas por asignatura):** Integración de los objetivos semanales por asignatura (en minutos) como prioridad en el reparto de horas antes de distribuir los huecos sobrantes según dificultad y prioridad.
  * **Mejora adicional de personalización del perfil.** Incorporamos un selector de avatar con banderas de países y territorios y escudos de equipos de fútbol obtenidos mediante ESPN. Esta mejora visual surgió durante el desarrollo y queda fuera de HU16, que recoge las preferencias académicas del planificador. Las pruebas específicas están en [test_escudos.py](../../tests/test_escudos.py) y [avatar-flags.test.js](../../tests/avatar-flags.test.js).
  * **HU19 (Recordatorios):** Incorporada la configuración personalizada de antelación de avisos (0, 1, 3, 7, 14, 30 o 60 días).
  * **HU40 / HU41 (Modo claro/oscuro y diseño del panel principal):** Implementación y estabilización del cambio entre modo claro y modo oscuro en las distintas interfaces pudiendo hacer tanto en el inicio de sesión como en la pagina principal de la aplicación, además de ajustes para aprovechar mejor el ancho del panel principal.
  * **HU44 / HU45 / HU46 / HU47 (Juegos mentales para descansos):** Creación de la pestaña «Juegos mentales» integrando el reto diario de 5 ejercicios de ajedrez (conectado a Chess Puzzle API con 5 puzzles locales de reserva), Sudoku diario determinista con validación en servidor, 2048 y Simon con progreso guardado por usuario.
  * **Calidad, pruebas y auditoría documental (RTF e INVEST):** Realizada la auditoría completa de historias de usuario ('Indice-backlog.md`, `Analisis-INVEST-Historias-de-Usuario.md`), resolución de hallazgos de la Revisión Técnica Formal (RTF), actualización de la documentación técnica (`docs/tecnica/`) y ampliación de la suite automatizada (157 pruebas Jest y 178 pruebas Python). También se hicieron las RTFs a los grupos correspondiente del buscador de sombras y unimovil, y las actas para las revisiones a nuestro grupo.

* **Problemas encontrados:**
  * **Dificultad en la implementación del modo oscuro en algunas interfaces:** Al extender el tema oscuro (`theme.js` y `style.css`) a todas las vistas y componentes dinámicos aparecieron inconsistencias visuales y problemas de contraste en ciertos elementos, lo que obligó a realizar ajustes adicionales en CSS y ampliar las pruebas (`theme.test.js`) en commits posteriores.
  * **Dificultad para decidir la prioridad y distribución de horas en el plan de estudio:** Definir la lógica de reparto en `planificador.py` y `plan.js` resultó complejo al combinar objetivos semanales por asignatura, franjas libres, prioridad, dificultad y proximidad de exámenes/entregas sin generar concentraciones excesivas ni descuadres, requiriendo iterar el algoritmo y reforzar las pruebas (`test_reparto_horas.py`, `test_objetivos_semanales.py`).
  * **Problemas con las Historias de Usuario (definición, *overlap* y dependencias):** Durante la revisión del backlog y la RTF se detectaron historias con definiciones ambiguas, solapamientos funcionales (*overlap*, como HU03 absorbida por HU04, HU08/HU42 absorbidas por HU06/HU07 o HU22/HU24/HU25 absorbidas por HU18) y dependencias cruzadas que vulneraban el criterio *Independent* de INVEST, exigiendo reestructurar y depurar el catálogo.
* **Próximos pasos:** continuar con el desarrollo de la aplicación web, revisar la documentación de la wiki, y solucionar los problemas propuestos en la RTF.

#### Sprint Final

> Balance documentado de la review del **último sprint del proyecto**. No consta un acta de aceptación del Product Owner.

* **Logros alcanzados:** se cerraron la búsqueda por título de To-Dos combinada con el filtro de estado (**HU27**) y el ajuste de las métricas de Inicio a dos columnas a 768 px (**HU41**). Los cambios se integraron en [`dbb464c`](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/dbb464c9c267b4e22e73d20352a8ed7e6fcfd97f), con **219 pruebas de Python y 171 de Jest** registradas para esa revisión. Inicio conserva el resumen del plan aunque se retiraron las tarjetas de módulos. Dejamos la aplicación preparada para evaluarse en local, ya que el equipo decidió aplazar el alojamiento público.
* **Problemas encontrados:** la búsqueda se había incorporado al alcance de HU27 antes de estar disponible en la aplicación, y el ajuste de HU41 requería comprobar el ancho intermedio de 768 px. También quedaron comprobaciones de las RTF por cerrar, diferenciadas en el [seguimiento de hallazgos](../rtf/Seguimiento.md).
* **Conclusión de la review:** el último sprint dejó cerrado el alcance del incremento, con la búsqueda de To-Dos, el ajuste de Inicio y un recorrido de evaluación en local. El [balance del Sprint Final](Cierre-del-Sprint-Final.md) separa las historias entregadas de las que quedaron fuera. Registrar las pruebas de la etiqueta y las verificaciones pendientes de las RTF forma parte del cierre de la entrega, no de otro sprint.

#### Cómo evolucionó el resultado de los sprints

| Sprint | HU terminadas | HU que pasaron al siguiente | Pruebas al cierre |
|---|---|---|---|
| 1 | Ninguna (solo planificación) | — | — |
| 2 | HU20, HU21, HU27 | HU01, HU23 | — |
| 3 | HU01, HU23 | — | Primeras baterías en Python y Jest |
| 4 | HU04, HU05, HU12, HU19, HU26 | HU07 | Ampliadas con cada HU |
| 5 | HU06, HU07, HU13, HU16, HU40, HU44–HU47; avances en HU02, HU12, HU19 y HU41 | — | 178 Python y 157 Jest |

Los dos primeros sprints fueron los más flojos. En el Sprint 1 no programamos nada porque todo era nuevo: Scrum, GitHub y redactar historias. En el Sprint 2 empezamos a programar con Flask, SQLite y JavaScript sin experiencia previa y calculamos mal el tiempo, así que dos de las cinco historias quedaron a medias.

En el Sprint 3 aprendimos de eso y elegimos menos trabajo: terminamos lo pendiente y añadimos las primeras pruebas unitarias. Entregamos pocas funciones nuevas, pero a partir de ahí cada historia llevaba sus pruebas y el código era más fácil de cambiar sin romper nada.

En los Sprints 4 y 5 se nota el cambio: cinco historias en el Sprint 4 y la parte más difícil del proyecto, el plan semanal automático, en el Sprint 5. No todo mejoró: en el Sprint 4 todavía se nos quedó HU07 sin terminar por dedicar más tiempo del previsto al horario de clases. En el Sprint 5, además, las RTF nos hicieron ver que algunas historias estaban duplicadas o mal definidas, algo que en las reviews anteriores no habíamos detectado.

[Volver al índice](#indice)

<a name="scrum4"></a>

### 2.4. Sprint Retrospectives

#### Sprint 1 - Diseño y Definición del Backlog. Historias de usuario.

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-1)

**Análisis general sobre el flujo de trabajo empleado:** se empezó a trabajar con el método Scrum, intentando aplicar las técnicas relacionadas de este. Se escogieron una serie de tareas para realizar este Sprint y se fueron realizando a lo largo de las dos semanas. Se realizaron pequeños Daily Scrum entre clases o en el desplazamiento entre facultades y se comunicaron avances por un chat grupal.  
**Puntos que salieron bien:** la comunicación entre nosotros, al ser un grupo reducido, fue fácil y permitió saber qué se había avanzado.  
**Puntos que pueden mejorarse:** como se dijo en el Sprint review, al ser una nueva forma de trabajar, el flujo fue lento y a veces tedioso. Además, aunque se tenía en cuenta la duración del Sprint, se acabaron retrasando las tareas a la segunda mitad de este en lugar de un trabajo más repartido en el tiempo.  
**Cosas a recordar para futuros Sprints:** se debe gestionar mejor la realización de tareas en el tiempo del Sprint y tener en cuenta otros factores que pueden influenciarlo.

#### Sprint 2 — Selección de tecnologías y diseño inicial

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-2)

**Puntos que salieron bien**  
-Puesta en marcha y superación del arranque: A pesar de las dudas y dificultades iniciales sobre cómo organizar el trabajo en equipo, se logró romper la inercia inicial y poner en marcha el proyecto.  
-Adquisición de conocimientos básicos: El equipo comenzó a adquirir aprendizaje sobre nuevos lenguajes de programación y sobre la metodología de organización y documentación de sprints.   
-Conexión de componentes: Se logró completar la integración funcional entre las capas de front-end y back-end.  

**Problemas encontrados**  
-Dificultades con la Inteligencia Artificial: Hubo falta de experiencia previa trabajando con herramientas de IA, lo que derivó en problemas para entender y controlar el código generado por estas.   
-Cálculo de tiempos erróneo: Faltó criterio para juzgar el tiempo real que requería cada historia de usuario, derivando en una sobreestimación de la capacidad de trabajo que tenía el equipo.   
-Deficiencias en la coordinación: La falta de coordinación y comunicación fluida entre los miembros del equipo dificultó el avance conjunto.   

**A tener en cuenta para futuros Sprints**  
-Ajuste de la planificación: Evitar la sobreambición y ajustar las estimaciones a la capacidad real del equipo en cada sprint.  
-Cohesión de grupo: Fomentar el trabajo en equipo y mejorar la comunicación continua entre los integrantes.   
-Dominio técnico e IA: Incrementar la familiarización con los nuevos lenguajes de programación y mejorar la comprensión crítica del código generado por IA antes de integrarlo.

#### Sprint 3 — Pruebas unitarias y nuevas funcionalidades

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-3)

**Puntos que salieron bien**  
La coordinación entre los miembros del equipo fue mejor a la hora de trabajar en el proyecto y, sobre todo, la estimación de tiempo sobre las tareas mejoró, haciendo que no quedasen historias de usuario sin hacer o terminar a diferencia del anterior Sprint. En relación a lo último, se tuvo más en cuenta la gestión de riesgos para elegir un Sprint backlog reducido tomando como un factor los exámenes que teníamos.  
También mejoró nuestro modo de trabajo con asistencia de la IA en comparación al Sprint pasado gracias a la adición de comentarios que hicieron mejor nuestro entendimiento del código ya presente y el que se llegase a generar.

**Problemas encontrados**  
Aunque se mejoró el uso de la IA como fue dicho, aún es necesario familiarizarse más con las tecnologías que estamos utilizando para tener código de mejor calidad y trabajar de manera más fluida.  
Además, la incorporación de las pruebas unitarias a mitad del Sprint, aunque llegaron a completarse por la menor carga elegida en el Sprint backlog, fue algo que no teníamos en cuenta como un riesgo. El desarrollo del código usando el TDD y estas pruebas unitarias también disrumpió un poco nuestro flujo de trabajo e hizo que se tuviera que adaptar a ello.  

**A tener en cuenta para futuros Sprints**  
 - El desarrollo fue lento al principio del Sprint, por lo que debería de mejorarse la distribución para futuro.  
 - Como fue dicho anteriormente, se debe mejorar nuestro manejo del código y las tecnologías utilizadas.
 - Se debe de seguir utilizando el TDD para la implementación de las futuras funcionalidades de la aplicación web.

#### Sprint 4 — Gestión académica por asignatura, tareas, recordatorios y planificación horaria

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-4)

**Puntos que salieron bien**
- **Consolidación del núcleo académico y del horario:** Se completó con éxito todo el bloque funcional asociado a las asignaturas individuales (temario, tareas con entregas, recordatorios, dificultad y prioridad) junto con la creación del horario de clases, dotando a la aplicación de una base sólida para la organización semanal.
- **Mayor madurez técnica y calidad del código:** A diferencia de sprints anteriores, el equipo integró migraciones seguras en SQLite, validaciones robustas en el backend y una batería de pruebas unitarias para respaldar cada nueva funcionalidad.
- **Uso más efectivo de herramientas de apoyo:** Se mejoró la capacidad para guiar y revisar el código generado con asistencia de IA, integrándolo de forma más limpia en la arquitectura existente.

**Problemas encontrados**
- **Dependencia entre bloques funcionales:** El módulo de calendario semanal requería tener cerrada previamente la estructura del horario de clases, lo que retrasó su arranque frente al resto de historias.

**A tener en cuenta para futuros Sprints**
- **Definir responsables claros desde el Sprint Planning:** Asignar desde el primer día paquetes de trabajo desacoplados con hitos intermedios a mitad de sprint para detectar retrasos a tiempo y lograr completar el 100 % del Sprint Backlog.
- **Priorizar el calendario semanal y el motor de planificación:** Centrar los esfuerzos del próximo sprint en completar el calendario semanal (HU07) y las dependencias necesarias para el generador automático de planes de estudio (HU06).

#### Sprint 5

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-5)

**Puntos que salieron bien**  
Al tener ya la experiencia de anteriores Sprints, en este se pudieron desarrollar bastantes más historias de usuario sin excederse con la planificación inicial ni acabar dejando alguna pendiente. Además, se aplicó correctamente el "commit extensive" en que nos propusimos mejorar en el anterior Sprint, haciendo commits y push al repositorio remoto de forma más frecuente tras cada adición funcional.  
Además, se ha mejorado también en el uso de la documentación tanto en la wiki como en el docs del código y la comunicación dentro del equipo sobre los avance que ha hecho cada uno.  
Finalmente, se han intentado resolver ya los problemas con las historias de usuario que llevábamos arrastrando, lo que hizo que se trabajase con menor confusión o incertidumbre sobre  las HU.

**Problemas encontrados**  
Se han producido problemas sobre todo con las RTF (tanto las redactadas como las recibidas). En su mayoría se han debido a la inexperiencia con ellas, haciendo que no se tuviese una idea clara de cómo debían hacerse o escribirse. Además, la comunicación con otros grupos y encuadre de horarios para hacer las reuniones y actas resultó complicada.

**A tener en cuenta para futuros Sprints**  
Acercándonos ya al final del proyecto, nos queda pulir completamente nuestra metodología de trabajo y revisar que todo lo que tenemos está hecho de manera correcta con ayuda de las RTFs que nos hicieron los demás grupos.

#### Sprint Final

> Balance retrospectivo del **último sprint del proyecto**, basado en el seguimiento documentado. No consta un acta separada de la reunión.

**Puntos que salieron bien**  
Las RTF nos ayudaron a convertir observaciones generales en comprobaciones concretas. En HU27 verificamos cómo se combinan la búsqueda y el estado; en HU41 comprobamos un ancho en el que el problema se podía reproducir. Enlazar esos casos con el backlog y la memoria hizo más fácil explicar por qué se dio por terminado cada cambio.

**Problemas encontrados**  
Algunas fichas y documentos quedaron desactualizados mientras cambiaba la aplicación. Eso obligó a volver sobre el catálogo y los anexos durante el cierre. Tampoco todos los cambios pasaron por una revisión de otra persona: la integración de G5-08 quedó registrada como excepción, con sus pruebas. Los resultados de una revisión anterior no acreditan por sí solos la versión que se entregará.

**Conclusión del proyecto**  
Terminamos con una forma más clara de acreditar lo que habíamos hecho: cada corrección importante debía tener un criterio comprobable, una prueba y un commit de referencia. La revisión por otra persona fue la parte que menos consolidamos. Al cerrar el proyecto dejamos distinguidas las comprobaciones realizadas, las pendientes y las excepciones registradas.

#### Cómo evolucionó nuestra forma de trabajar

Si leemos las retrospectivas seguidas, se repiten los mismos temas. Algunos los fuimos corrigiendo y otros no:

| Tema | Al principio | Al final |
|---|---|---|
| Estimar la capacidad | En el Sprint 2 nos comprometimos a más de lo que podíamos hacer | Desde el Sprint 3 elegimos backlogs a nuestra medida y en el Sprint 5 no quedó nada pendiente |
| Coordinación | En el Sprint 2 faltó comunicación entre nosotros | En el Sprint 4 propusimos asignar responsables desde el planning y en el Sprint 5 cada uno contaba mejor lo que había hecho |
| Uso de la IA | En el Sprint 2 no entendíamos bien el código que generaba | Comentamos el código en el Sprint 3 y en el Sprint 4 ya sabíamos guiarla y revisar lo que generaba |
| Prácticas técnicas | Sin pruebas ni costumbre de subir cambios a menudo | Pruebas desde el Sprint 3 y commits pequeños y frecuentes en el Sprint 5 |
| Reparto del tiempo | En el Sprint 1 dejamos el trabajo para la segunda semana | En el Sprint 3 seguimos arrancando lento y en el Sprint 4 HU07 se quedó fuera |

Lo que mejor funcionó fue ajustar el backlog a lo que realmente podíamos hacer: es la razón de que pasáramos de dejar historias a medias a terminarlas todas. También ganamos soltura con las herramientas, tanto técnicas como la IA.

Lo que no conseguimos resolver del todo fue el reparto del trabajo a lo largo del sprint: casi siempre arrancábamos despacio y acumulábamos tareas al final. Tampoco llegamos a aplicar la revisión del código por otro compañero que pedía nuestra Definition of Done. Y las RTF del Sprint 5 nos costaron más de lo esperado, tanto hacerlas como coordinarnos con los otros grupos.

[Volver al índice](#indice)

<a name="scrum5"></a>

### 2.5. Sprint Plannings

#### Sprint 1 - Diseño y Definición del Backlog. Historias de usuario.

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-1)

Establecer la visión general de la idea del proyecto, además de sus funcionalidad y product backlog inicial:
* Definir las Historias de Usuario iniciales del Product Backlog y registrarlas como Issues en GitHub.
* Configurar el tablero Kanban en GitHub Projects para gestionar el flujo de trabajo (Workflow).
* Empezar la documentación en GitHub (además de las Historias de Usuario, el read.me, licencia, etc).  
No hay un Sprint backlog pues es en este primer Sprint en el que desarrollaremos las Historias de Usuario que tomaremos para realizar en los siguientes.

#### Sprint 2 — Selección de tecnologías y diseño inicial

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-2)

Seleccionar la pila tecnológica de la aplicación e implementar/diseñar la estructura base y las funcionalidades de registro, inicio de sesión, lista de To-Dos, gestión de asignaturas y apartado individual por asignatura.

- Sprint Goal: Seleccionar tecnologías, definir la arquitectura base y diseñar/desarrollar registro, inicio de sesión, To-Dos, gestión de asignaturas y apartado individual por asignatura.
- Sprint Backlog completo: HU01, HU20, HU21, HU23 y HU27.
- Capacidad estimada: 6 días de trabajo distribuidos entre los 5 integrantes del equipo.
- Plan de ejecución: El equipo se autoorganiza dividiendo las historias en tareas de interfaz (HTML/CSS/JS) y API backend (Flask/Python) asignadas en el tablero Kanban.
- Seguimiento: Inspección diaria en los Daily Scrums de 15 minutos mediante el seguimiento de las tarjetas en el tablero de GitHub Projects.

#### Sprint 3 — Pruebas unitarias y nuevas funcionalidades

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-3)

Codificar pruebas unitarias para el código ya hecho en anteriores Sprints y estar seguros de que se pasan estos tests, además de comentarlo para mejor entendimiento y trabajo con este. En caso de encontrar errores con estos tests, modificar el código para que se pasen. También arreglar y completar partes de la documentación según el feedback dado en clase y continuar con el desarrollo de la aplicación web implementando más historias de usuario (HU01 y HU23 sobre la gestión de asignaturas).

- Sprint Goal: las metas mencionadas en el anterior apartado.
 - Sprint backlog completo: HU01, HU23, test unitarios.
 - Plan de ejecución: se intentarán corregir los errores anteriores lo antes posible para poder trabajar correctamente en el desarrollo de nuevo código. Las nuevas historias de usuario a desarrollar se harán con el método de Test Driven Development, usando test unitarios que también se harán para el código ya hecho, repartiendo esta responsabilidad entre todos los integrantes del grupo.
 - Seguimiento: se seguirá usando el seguimiento de las tarjetas en el tablero de GitHub Projects para ver la progresión del trabajo y Daily Scrums cuando sea posible ya sea en persona (en clase) o brevemente por chat grupal.

#### Sprint 4 — Gestión académica por asignatura, tareas, recordatorios y planificación horaria

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-4)

Continuar añadiendo funcionalidades a la aplicación, en concreto en relación con la creación de un horario semanal y un calendario, así como completar el apartado de gestión de asignaturas con la gestión individual de cada una de ellas dentro de su pestaña personal (tareas, entregas, temario, recordatorios, dificultad y prioridad).

- **Sprint Goal:** Completar la gestión académica individual dentro de cada asignatura (tareas, entregas, temario, recordatorios, dificultad y prioridad) e incorporar la creación de horario de clases y calendario semanal.
- **Sprint Backlog completo:** HU04, HU05, HU07, HU12, HU19 y HU26.
- **Plan de ejecución:** El equipo divide el trabajo entre las funcionalidades internas del apartado de asignaturas (HU04, HU12, HU19, HU26) y el bloque de planificación temporal (HU05 y HU07), desarrollando tanto la capa de servidor (Flask/SQLite) como la interfaz (HTML/CSS/JS) y sus pruebas unitarias.
- **Seguimiento:** Revisión periódica del avance y resolución de bloqueos mediante reuniones de seguimiento del equipo y actualización del estado de las tarjetas en GitHub Projects.

#### Sprint 5

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-5)

El objetivo de este Sprint va a ser continuar con la implementación de historias de usuario, centrándonos en la generación de un plan de estudio ahora que ya están otras funcionalidades que la complementan/apoyan, y acompañándolo con otras historias de usuarios como las diseñadas para la accesibilidad o personalización de la aplicación web.

El Sprint backlog propuesto anteriormente fue elegido para cumplir el Sprint goal, intentando implementar estas funcionalidad usando TDD trabajando todo el equipo en ellas. Se ha elegido una mayor cantidad de historias de usuario en comparación a otros Sprints, pero estimamos que se podrán realizar todas gracias a la mayor familiaridad con el flujo de trabajo. También aplicaremos de mejor manera la metodología de "commit intensive" intentando subir al repositorio remoto los cambios que hagamos de forma mas frecuente.

#### Qué cambiamos de un sprint al siguiente

En la retrospectiva del [Sprint 1](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-1) apuntamos algo bastante concreto: sabíamos cuánto duraba el sprint y, aun así, buena parte del trabajo se nos quedó para la segunda mitad. Para el [Sprint 2](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-2) pusimos una cifra a nuestra disponibilidad. Calculamos seis días de trabajo entre los cinco integrantes y escogimos cinco historias. Al llegar a la review se podía crear una cuenta, iniciar sesión y usar la lista de To-Dos. Las otras dos historias, la gestión de asignaturas (HU01) y la pantalla de cada asignatura (HU23), ya tenían su pestaña en la aplicación, pero seguían en progreso. Esa diferencia entre tener la pantalla y poder enseñar la funcionalidad completa fue importante para decidir por dónde seguir.

El [Sprint 3](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-3) empezó, por tanto, con dos historias que ya conocíamos. Con los exámenes cerca, decidimos terminarlas y dedicar el resto del esfuerzo a probar lo que llevábamos hecho. Era la primera vez que preparábamos pruebas unitarias para este proyecto. Tuvimos que aprender a usar unittest para el backend y Jest para el frontend, además de pensar qué debía comprobar cada prueba. Al cierre pudimos enseñar la gestión de asignaturas y su apartado individual, y quedaron pruebas para volver a comprobar funciones de sprints anteriores. Si se mira solo el número de historias cerradas, se pierde una parte importante del trabajo de esas semanas.

Para el [Sprint 4](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-4) volvimos a ampliar el backlog. Esta vez ya contábamos con las pruebas al planificar cada funcionalidad. El ajuste más claro llegó al final, con dos historias que en el backlog podían parecer muy parecidas. HU05 servía para registrar las horas en las que el alumno tenía clase. HU07 debía mostrar las sesiones que le correspondía estudiar durante la semana. Cerrar bien el horario de clases nos llevó el margen que quedaba, así que dejamos el calendario de estudio para el sprint siguiente. En la review quedó identificado qué podía hacer ya el usuario y qué pantalla seguía pendiente.

En el [Sprint 5](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-5) retomamos ese calendario junto con el generador del plan (HU06). Las dos historias se entienden mejor con un ejemplo: si un alumno tiene clase el lunes por la mañana y una entrega el jueves, el generador tiene que respetar las horas ocupadas y tener en cuenta el plazo al repartir el estudio. Después, el alumno necesita ver en qué día y a qué hora le ha quedado cada sesión. Eso es lo que aportaba el calendario. También se podían bloquear horas en una fecha concreta. Si ese mismo alumno quería reservar todos los lunes por la tarde de forma recurrente, seguía pendiente HU02. La distinción importa al leer el cierre del sprint porque «configurar la disponibilidad» podría referirse a cualquiera de las dos cosas.

También hubo propuestas que quedaron a medias en la documentación. En la retrospectiva del Sprint 4 propusimos asignar responsables desde el primer día y fijar controles a mitad del sprint. En el planning del Sprint 5 sí aparece el compromiso de subir cambios al repositorio con más frecuencia, y la retrospectiva posterior recoge que lo hicimos. En cambio, al volver a ese planning no podemos saber quién iba a revisar cada bloque ni en qué fecha. Para otro sprint, dejar esos dos datos al lado de cada tarea nos habría permitido comprobar después si detectamos los retrasos a tiempo.

#### Resumen de cómo influyeron las estimaciones en los plannings

Las estimaciones iniciales no permitieron distribuir con precisión el trabajo por sprints: se expresaron en días, sin distinguir esfuerzo efectivo y duración calendario, y no llevaban registrado el tiempo real empleado. Incluso así, el equipo pudo utilizar las reviews y retrospectivas para ajustar los plannings posteriores:

* Después del Sprint 2 se redujo el alcance del Sprint 3. Al arrastrar HU01 y HU23, se seleccionaron esas dos historias junto con pruebas y documentación, y ambas pudieron cerrarse.
* El Sprint 4 amplió de nuevo el backlog y dejó HU07 pendiente. Al planificar el Sprint 5 se comprobó que el calendario dependía de tener cerrado el motor de planificación y las restricciones horarias.
* En el Sprint 5 se volvió a incluir un alcance mayor porque el equipo ya tenía experiencia con las tecnologías, las pruebas y la integración. La revisión confirma que el sprint terminó sin arrastrar HU previstas a otro sprint, aunque no permite medir cuánta diferencia hubo entre el esfuerzo estimado y el real.

La evolución detallada de las estimaciones, sus causas y la propuesta metodológica se analiza en el apartado [4. Reflexión sobre las estimaciones](#4-reflexión-sobre-las-estimaciones).

[Volver al índice](#indice)

<a name="scrum6"></a>

### 2.6. Product Backlog

Nuestro Product Backlog son las issues del repositorio. Empezó con 20 historias y terminó con 48 identificadores, aunque no todos son funcionalidades distintas: nueve acabaron absorbidos por otra historia. Las fechas de este apartado son las de creación y cierre de las issues y las de los commits que cambiaron las fichas. La lista completa, con estado, prioridad y dependencias, está en el [índice del backlog](../scrum/Indice-backlog.md).

#### Cuándo entró cada historia

| Fecha | Historias | Por qué entraron |
| --- | --- | --- |
| 30 sep. (Sprint 1) | HU01 a HU20 | Primera definición del producto: asignaturas, exámenes, tareas, disponibilidad, generación del plan, seguimiento y cuentas de usuario. |
| 6 oct. (Sprint 2) | HU21 a HU27 | Separamos el inicio de sesión del registro, que estaban juntos en HU20. Añadimos el apartado de cada asignatura, el temario, la lista de To-Dos y tres historias de estadísticas. |
| 2 nov. (Sprint 3) | HU28 y HU29 | Con la lista de To-Dos ya en uso, echamos en falta filtrarla y buscar en ella. |
| 10 nov. (Sprint 4) | HU30 a HU39 | Hasta entonces no había ninguna historia de accesibilidad. Entraron seis, junto con la exportación de datos y dos mejoras para no perder cambios por error. |
| 21 y 22 nov. (Sprint 5) | HU40 a HU44 | Surgieron al usar la aplicación: modo oscuro, aprovechar el ancho de la pantalla, recuperar la contraseña y el reto de ajedrez para los descansos. |
| 23 y 24 nov. (Sprint 5) | HU45 a HU48 | Sudoku, 2048 y Simon completaron los juegos para los descansos. HU48, el ranking entre amigos, entró como propuesta. |

#### Qué historias cambiaron y por qué

El problema principal del backlog inicial fueron las historias repetidas. El 19 de octubre Antonio lo avisó en la issue [#31](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/31): teníamos las estadísticas repartidas en cuatro historias, y HU09 pedía mostrar las horas de cada sesión cuando un calendario sin horas no sirve de nada. Tardamos en hacerle caso. Las primeras duplicadas se cerraron el 10 de noviembre y la última, HU09, el 8 de diciembre.

| Fecha | Cambio | Motivo |
| --- | --- | --- |
| 6 oct. | HU20 se divide en HU20 y HU21 | Registrarse e iniciar sesión se podían desarrollar y probar por separado. |
| 10 nov. | HU22, HU24 y HU25 pasan a HU18 | Eran datos de una misma pantalla de estadísticas. |
| 10 nov. | HU08 pasa a HU06 | Ordenar por prioridad es parte de lo que hace el generador del plan. |
| 17 nov. | HU03 pasa a HU04 | Los exámenes se gestionan en el mismo sitio que las tareas y entregas. La issue cambió de título y la ficha se unificó el [23 de noviembre](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/dff440d7f6995cdb2512e068b87cea654e7769a8). |
| 21 nov. | HU42 se cierra el mismo día que se crea | Repetía lo que ya pedían HU06, HU07 y HU11. |
| 24 nov. | El ranking pasa de HU55 a HU48 | Se había numerado con el número de su issue, [#55](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/55). Le dimos el identificador que le tocaba. |
| 27 nov. | HU28 y HU29 pasan a HU27 | El filtro y la búsqueda actúan sobre la misma lista. La estimación de HU27 subió de [1 a 3 días](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f7ab848ce331f7abffdf4c027e7f09ac36b56096). |
| 8 dic. | HU09 pasa a HU07 | Las horas de inicio y fin son un criterio de aceptación del calendario. |
| 8 dic. | HU02 y HU41 se reabren | Se habían dado por cerradas y, al repasar los criterios, faltaba algo en cada una: la disponibilidad que se repite cada semana en HU02 y la distribución a 768 px en HU41. |
| 14 dic. | Cierre de HU27 y HU41 en el Sprint Final | Se completó la búsqueda por título combinada con el filtro de estado y se corrigió la distribución de las métricas a 768 px. |

Estos cambios también nos enseñaron a fijarnos en qué se había aceptado exactamente. HU27 se terminó en el Sprint 2 como una lista sencilla. Al absorber HU29 pasó a incluir la búsqueda por título. La lista de octubre siguió funcionando mientras completábamos ese nuevo criterio en el Sprint Final.

#### Qué historias salieron hacia los sprints

| Sprint | Historias seleccionadas | Qué volvió al backlog |
| --- | --- | --- |
| [Sprint 1](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-1) | Ninguna: el trabajo fue escribir el propio backlog | — |
| [Sprint 2](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-2) | HU01, HU20, HU21, HU23 y HU27 | HU01 y HU23 |
| [Sprint 3](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-3) | HU01 y HU23 | — |
| [Sprint 4](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-4) | HU04, HU05, HU07, HU12, HU19 y HU26 | HU07 |
| [Sprint 5](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-5) | HU06, HU07, HU13, HU16, HU40, HU41 y HU44 a HU47 | HU41, al reabrirse el 8 de diciembre |

No todo siguió ese camino. El filtro de To-Dos (HU28) se terminó el 3 de noviembre y los descansos entre sesiones (HU11) se hicieron con el generador, sin que ninguna de las dos apareciera en un Sprint Backlog. Con los minijuegos ocurrió algo parecido: las issues de HU45 a HU47 se crearon el 24 de noviembre, un día después de subir el código.

#### Cómo queda el backlog al cierre

| Situación | Número | Historias |
| --- | ---: | --- |
| Terminadas | 21 | HU01, HU04 a HU07, HU11 a HU13, HU16, HU19 a HU21, HU23, HU26, HU27, HU40, HU41 y HU44 a HU47 |
| Incompletas | 0 | — |
| Absorbidas | 9 | HU03, HU08, HU09, HU22, HU24, HU25, HU28, HU29 y HU42 |
| Sin implementar | 18 | HU02, HU10, HU14, HU15, HU17, HU18, HU30 a HU39, HU43 y HU48 |

El [anexo de las 18 historias fuera de la entrega](HU-fuera-de-la-entrega.md) recoge qué falta en cada caso. HU10, HU14 y HU15 necesitan guardar cada sesión de estudio en la base de datos, algo que aún no hacemos. HU18 necesita que las sesiones se guarden y que se registre su estado mediante HU14, para calcular estadísticas sobre las sesiones realizadas. No depende de poder editarlas (HU10) ni replanificarlas (HU15). Las de accesibilidad (HU30 a HU35) se quedaron fuera por falta de tiempo y por cómo nos organizamos, como se explica en el anexo. HU43 requiere un servicio de correo, y HU48 habría que dividirla antes de poder planificarla.

Mirándolo ahora, añadimos historias con más facilidad de la que revisábamos las que ya teníamos. Las diez del 10 de noviembre siguen sin hacerse, y en el Sprint 5 entraron cuatro minijuegos mientras HU02, que es más importante para el planificador, seguía pendiente. En otro proyecto revisaríamos los duplicados antes de cada planning y no meteríamos una historia nueva en un sprint sin compararla antes con las prioritarias que siguen esperando.

[Volver al índice](#indice)

<a name="scrum7"></a>

### 2.7. Sprint Backlog

Las estimaciones se expresan en días orientativos de esfuerzo del equipo. Las asignaciones individuales pueden consultarse en las issues cuando constan. Las tablas distinguen el alcance, las tareas y la comprobación prevista. Las evidencias de cierre permiten contrastar el resultado, aunque no siempre permiten fechar cada tarea.

#### Sprint 1 — Sprint Backlog
**Proyecto:** Planificador de Estudios · IS1, UCM · **Equipo:** Grupo 6  
**Repositorio:** [main](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios) · **Tablero:** To Do → In Progress → In Review → Completed  

##### Datos y correspondencia con la Wiki
**Periodo:** 18/09/2026–02/10/2026 (dos semanas). **Denominación de la Wiki:** «Diseño y Definición del Backlog. Historias de usuario». [Sprint 1 en la Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-1).

La página de este sprint indica expresamente que **no hubo Sprint Backlog funcional**, porque la finalidad era elaborar las historias de usuario que se seleccionarían en los sprints siguientes. Por tanto, las tareas S1-01 a S1-07 de este documento forman un **desglose de gestión del propio sprint**, no historias funcionales comprometidas entonces ni una lista original de la Wiki. Se respetan los objetivos de esa página: redactar HU e Issues, configurar GitHub Projects y comenzar README, licencia y documentación.

La review registra que se completaron la planificación inicial y el tablero. La retrospectiva comenta que la comunicación mediante conversaciones breves y chat funcionó, pero el trabajo se concentró excesivamente en la segunda mitad de las dos semanas. **Mejora para el Sprint 2:** repartir antes las tareas y hacer seguimiento más frecuente.

##### Objetivo del Sprint
Dejar preparado un producto realizable y un flujo de trabajo compartido: alcance inicial del planificador, historias de usuario verificables, tecnologías, repositorio y tablero para comenzar la construcción del MVP.

##### Selección y alcance
Desglose operativo del trabajo del primer sprint, no un Sprint Backlog funcional formal. Las historias funcionales aún no se consideran entregadas solo por estar especificadas; HU20, HU21 y HU27 se preparan para implementarse en el Sprint 2. Criterio de éxito: backlog inicial priorizado, equipo alineado en la tecnología y proyecto organizado en GitHub.

##### Trabajo comprometido
| ID | Elemento de trabajo | Desglose de tareas técnicas/documentales | Esfuerzo | Criterio de verificación |
|---|---|---|---:|---|
| S1-01 | Visión y alcance | Definir problema, usuarios, objetivos y primera versión; identificar restricciones | 1 d | README con alcance y objetivos coherentes |
| S1-02 | Product Backlog | Escribir HU en formato «como/quiero/para», valor, estimación y criterios de aceptación; ordenar por valor | 2 d | Issues consultables y priorizadas |
| S1-03 | Revisión de HU | Revisar INVEST, detectar solapes y dependencias; establecer HU básicas de acceso y tareas | 1 d | Criterios observables y lista de dependencias |
| S1-04 | Tecnología y arquitectura | Decidir Flask/Python + HTML/CSS/JavaScript + SQLite; describir comunicación HTTP/JSON | 1 d | Decisión documentada y organización de carpetas |
| S1-05 | Repositorio y proceso | Preparar `main`, README, Issues y tablero con columnas acordadas | 1 d | Repositorio navegable y flujo de seguimiento |
| S1-06 | Prototipo de interfaz | Bosquejar inicio de sesión, registro y lista de To-Dos; detectar campos necesarios | 1 d | Estructura suficiente para iniciar Sprint 2 |
| S1-07 | Calidad de partida | Definir definición de terminado: código, criterios de aceptación, pruebas, revisión y documentación | 0,5 d | Checklist de calidad reutilizable |

**Carga de referencia:** 7,5 días-esfuerzo distribuidos entre integrantes; no equivale a duración calendario del sprint.

##### Dependencias y orden
1. Definir visión y alcance antes de cerrar las HU.
2. Priorizar historias antes de seleccionar incrementos funcionales.
3. Decidir arquitectura antes de implementar endpoints.
4. Tener tablero e Issues operativos para seguir los cambios en el siguiente sprint.

##### Seguimiento
| Momento | Columna y actividad | Evidencia esperada |
|---|---|---|
| Inicio | To Do: alcance, backlog, tecnología, repositorio | README inicial, issues |
| Durante | In Progress: refinamiento, validación INVEST y prototipos | Actualizaciones documentadas |
| Revisión | In Review: detectar ambigüedades, duplicados y estimaciones incoherentes | Fichas contrastadas |
| Cierre | Completed para artefactos aprobados; lo funcional pasa al Sprint 2 | Selección de HU20/HU21/HU27 |

##### Definición de terminado aplicada
- Historias identificables, entendibles y con criterios de aceptación comprobables.
- Valor y estimación presentes en las fichas; dependencias críticas visibles.
- Repositorio y tablero accesibles; decisiones técnicas coherentes con el producto.
- Elementos no implementados siguen en Product Backlog: no marcar como funcional una maqueta.

##### Riesgos y tratamiento
| Riesgo | Efecto | Respuesta |
|---|---|---|
| Backlog demasiado grande | Pérdida de foco | Escoger MVP pequeño y ordenar por valor |
| Solapamiento de HU | Doble trabajo | Revisar INVEST y relaciones |
| Cambio de stack | Retrabajo | Fijar stack mínimo y justificarlo |
| Plan sin pruebas | Defectos tardíos | Adoptar DoD desde el inicio |

##### Revisión del incremento y transición
**Resultado de etapa:** base del proyecto y backlog inicial definidos; el siguiente incremento se centra en cuentas y To-Dos. **No se contabiliza ninguna HU de negocio como implementada en este sprint.**

**Acciones para Sprint 2:** iniciar estructura Flask, tablas de usuarios y To-Dos, formularios de registro/login y CRUD de notas rápidas. Consultar [README](../../README.md) y [HU20](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/20), [HU21](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/22), [HU27](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/29).

#### Sprint 2 — Sprint Backlog
 
**Periodo:** 02/10/2026–20/10/2026 · **Estado:** Finalizado  

##### Correspondencia con la Wiki
**Fuente principal:** [Sprint 2 en la Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-2). **Referencia de cierre reconstruida:** [`a61cbc3`](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/tree/a61cbc3), correspondiente al estado de `main` al 20/10/2026 según la wiki.

El equipo seleccionó cinco historias y estimó una capacidad de **6 días de trabajo repartidos entre 5 integrantes**. La wiki no detalla asignaciones individuales.

##### Objetivo del Sprint
Elegir la pila técnica y definir la estructura de la aplicación. El equipo se propuso implementar registro, inicio de sesión y To-Dos, y avanzar en la gestión de asignaturas y su vista individual.

##### Historias seleccionadas
| Historia | Issue | Valor | Estimación orientativa | Entregable previsto | Estado en la revisión |
|---|---|---|---:|---|---|
| HU20 Registro | [#20](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/20) | Alto (transversal) | 2 d | Alta de usuario con contraseña hasheada | Completada |
| HU21 Inicio de sesión | [#22](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/22) | Alto (transversal) | 1 d | Acceso y cierre de sesión | Completada |
| HU27 Lista de To-Dos | [#29](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/29) | Medio | 1 d | CRUD de tareas rápidas por cuenta | Completada |
| HU01 Gestión de asignaturas | [#1](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/1) | — | — | Gestión básica de asignaturas | En progreso |
| HU23 Apartado individual por asignatura | [#24](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/24) | — | — | Vista individual de cada asignatura | En progreso |

Las estimaciones orientativas de HU20, HU21 y HU27 suman 4 días de esfuerzo. No son el total de capacidad estimada del equipo.

##### Desglose y secuencia técnica
| Tarea | Actividad | Dependencia | Verificación |
|---|---|---|---|
| S2-01 | Crear la entrada Flask en `app.py` y organizar `templates/` y `static/` | Sprint 1 | La página principal se renderiza |
| S2-02 | Crear tabla `usuarios` y acceso SQLite | S2-01 | Persisten nuevas cuentas |
| S2-03 | Formularios de registro y endpoint `/api/registro` | S2-02 | Valida entradas, rechaza duplicados, hash de contraseña |
| S2-04 | Endpoint `/api/login`, sesión y logout | S2-03 | Credenciales correctas/incorrectas; sesión revocable |
| S2-05 | Tabla de To-Dos y operaciones listar/crear | S2-04 | Los datos pertenecen al usuario |
| S2-06 | Editar, completar y eliminar To-Dos | S2-05 | Se actualiza el estado y persiste |
| S2-07 | Interfaz: formularios, listado, mensajes de error y estados vacíos | S2-03 a S2-06 | Flujo completo en navegador |
| S2-08 | Casos negativos: sesión ausente, IDs ajenos, entradas inválidas | S2-04 a S2-06 | Sin exposición entre cuentas |
| S2-09 | Preparar navegación para asignaturas | S2-01 | Diseño y alcance listos para Sprint 3 |

##### Seguimiento de trabajo
| Etapa | Prioridad | Estado de salida |
|---|---|---|
| Arranque | Servidor, esquema, registro y login | Base lista para implementar CRUD |
| Desarrollo | APIs y pantalla de To-Dos | CRUD funcional en ambiente local |
| Integración | Aislamiento por usuario y mensajes | Comprobación integrada |
| Revisión/cierre | HU20, HU21, HU27 y diseño de asignaturas | Incremento utilizable; HU01/HU23 continúan |

##### Criterios de aceptación mínimos
1. No registrar emails vacíos o duplicados; la contraseña no se almacena en claro.
2. Autenticación válida crea sesión; credenciales inválidas reciben rechazo.
3. Un usuario ve y manipula solamente sus To-Dos y no los de otro usuario.
4. Las tareas conservan título y estado después de recargar la web.
5. La interfaz comunica errores sin aparentar éxito.

##### Dependencias, incidencias y alcance
HU21 requiere HU20 y la tabla usuarios. HU27 necesita autenticación, persistencia y controles de pertenencia. Las funciones de planificador aún no forman parte del objetivo de este incremento. La revisión de seguridad debe acompañar las pruebas; la clave de sesión fija que aparece en versiones posteriores no es válida para un despliegue público.

##### Incremento y siguiente Sprint
La revisión de la wiki registra HU20, HU21 y HU27 como completadas. HU01 y HU23 quedaron en progreso, aunque la aplicación ya contaba con una pestaña de asignaturas. **Siguiente paso:** terminar HU01 y HU23, estabilizar navegación por asignaturas y ampliar pruebas de backend y frontend.

**DoD:** endpoint y pantalla integrados, datos persistentes, validaciones y permisos comprobados, documentación actualizada y trabajo revisable.

#### Sprint 3 — Sprint Backlog


##### Datos y correspondencia con la Wiki
**Periodo:** 20/10/2026–03/11/2026 (dos semanas). **Estado:** Terminado. [Sprint 3 en la Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-3).

La Wiki establece explícitamente tres componentes del Sprint Backlog: **HU01, HU23 y pruebas unitarias**. El objetivo incluye probar y corregir código de sprints anteriores, comentar el código para hacerlo comprensible y mejorar la documentación según el feedback de clase. El plan de ejecución declara la intención de aplicar **Test Driven Development (TDD)** y repartir la responsabilidad de las pruebas entre el equipo. El seguimiento se lleva con GitHub Projects y Daily Scrums presenciales o por chat.

La review refleja que se completaron las dos HU y las pruebas de frontend/backend, pero que el volumen de pruebas limitó el desarrollo de otras funcionalidades. Se priorizaron las pruebas y la calidad sobre incrementar artificialmente el número de HU, dejando los horarios y el planificador para iteraciones futuras.

##### Objetivo del Sprint
Pasar de una aplicación de cuentas y To-Dos a un planificador con asignaturas propias y apartados individuales; añadir pruebas de regresión para estabilizar las funcionalidades previas.

##### Historias de usuario
| HU | Issue | Valor / estimación | Resultado esperado |
|---|---|---|---|
| HU01 Gestión de asignaturas | [#1](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/1) | Muy alto · 1 d | Alta, edición, borrado y listado por cuenta |
| HU23 Apartado individual | [#24](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/24) | Alto · 1 d | Navegación y detalle separado de la materia |
| Calidad transversal | [tests/](../../tests/) | Esfuerzo técnico | Suites de backend `unittest` y frontend Jest/jsdom |

**Esfuerzo de HU seleccionadas:** 2 días-esfuerzo; pruebas, integración y documentación se planifican como tareas adicionales.

##### Tareas del equipo
| ID | Actividad | Dependencia | Evidencia de aceptación |
|---|---|---|---|
| S3-01 | Revisar esquema de asignaturas: id, propietario, nombre | HU20/HU21 | Datos ligados a cuenta |
| S3-02 | Programar endpoints CRUD de asignaturas | S3-01 | Crear, listar, editar y borrar válidos |
| S3-03 | Construir formulario y lista de asignaturas | S3-02 | Acciones disponibles sin recargar innecesariamente |
| S3-04 | Crear la vista individual y navegación | S3-02/S3-03 | Solo muestra la asignatura seleccionada |
| S3-05 | Validar nombres, IDs ausentes y acceso de otra cuenta | S3-02 | Respuestas de error coherentes |
| S3-06 | Escribir tests de backend para auth, To-Dos y asignaturas | S3-01 a S3-05 | `python tests/run_tests.py` |
| S3-07 | Incorporar pruebas de DOM y acciones en JavaScript | S3-03/S3-04 | Jest + jsdom sobre frontend |
| S3-08 | Ejecutar regresión y documentar incidencias | S3-06/S3-07 | Fallos anotados y solución contrastada |
| S3-09 | Completar criterios, documentación y revisión | Todos | Fichas y rutas actualizadas |

##### Plan de ejecución
- **Inicio:** revisar el incremento del Sprint 2 y aislar la base de datos de pruebas para no modificar datos reales.
- **Primera integración:** persistencia por cuenta y endpoints de asignaturas.
- **Segunda integración:** apartado individual, navegación y controles de error.
- **Validación:** ejecutar la batería completa y probar independencia entre dos usuarios.
- **Cierre:** entregar HU01 y HU23 junto con las suites de regresión reproducibles.

##### Casos de prueba importantes
| Caso | Entrada | Resultado esperado |
|---|---|---|
| Alta correcta | Cuenta autenticada, asignatura válida | Se guarda y aparece en su lista |
| Modificación | ID propio y nuevo nombre | Dato actualizado |
| Borrado | ID propio | Deja de mostrarse |
| Permiso | ID de asignatura ajena | No acceder ni modificar |
| ID inexistente | Consulta/edición/borrado | Error controlado |
| Regresión | Login y To-Dos del Sprint 2 | Siguen funcionando |

##### Riesgos y controles
Riesgo de regresión al ampliar la API (ejecutar toda la batería), riesgo de acceso cruzado a datos (validar propietario en servidor), riesgo de pruebas que modifiquen `todos.db` (usar base temporal), y de interfaces inconsistentes (revisión conjunta de formularios).

##### Review, DoD y continuidad
**Incremento:** gestión y detalle de asignaturas, con tests básicos de backend y frontend, tal como documenta el [README](../../README.md). Criterios DoD: integración en `main`, aislamiento de usuario, errores controlados y pruebas con resultados consultables.

**Próximo sprint:** usar asignaturas como referencia de tareas académicas, horario y temario; conectar objetivos de dificultad y prioridad y añadir recordatorios.

#### Sprint 4 — Sprint Backlog

  

##### Datos y correspondencia con la Wiki
**Periodo:** 03/11/2026–17/11/2026 (dos semanas). **Estado:** Finalizado. [Sprint 4 en la Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-4).

La selección oficial de **seis HU** en la Wiki fue HU04, HU05, HU07, HU12, HU19 y HU26. La planificación dividió el trabajo en dos bloques: **gestión por asignatura** (HU04, HU12, HU19, HU26) y **planificación horaria** (HU05, HU07). El objetivo era desarrollar formularios y persistencia Flask/SQLite, frontend HTML/CSS/JS y pruebas.

La continuidad de **HU07 hacia Sprint 5** es expresa en la Wiki de Sprint 5: se encontraba pendiente del sprint anterior. Por ello, su presencia en este backlog es un **compromiso inicial del Sprint 4**, no prueba de entrega terminada en su cierre. La capacidad no se recalcula como si HU07 se hubiese completado dos veces.

##### Objetivo del Sprint
Convertir las asignaturas en una agenda académica utilizable: registrar tareas, entregas y exámenes, guardar horario de clases y temario, y visualizar recordatorios y calendario semanal.

##### Historias seleccionadas y estimación
| HU | Issue | Estimación | Alcance del incremento |
|---|---|---:|---|
| HU04 Actividades y exámenes | [#4](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/4) | 2 d | CRUD, fechas y vinculación opcional/obligatoria según tipo |
| HU05 Horario de clases | [#5](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/5) | 1 d | Franjas recurrentes y días no lectivos |
| HU12 Dificultad/prioridad | [#12](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/12) | 1 d | Parámetros por asignatura |
| HU19 Recordatorios | [#19](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/19) | 2 d | Próximos eventos y avisos |
| HU26 Temario | [#27](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/27) | 1 d | Gestión de temas dentro de materias |
| HU07 Calendario semanal | [#7](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/7) | 2 d | Vista de siete días; conectada con el motor HU06 |

**Suma orientativa de estimaciones:** 9 días-esfuerzo, con paralelización y dependencias. HU03 se consolida en HU04; HU09 en HU07; no contar esas fichas dos veces.

##### Desglose operativo
| Tarea | Trabajo | Bloqueos/dependencias | Prueba de aceptación |
|---|---|---|---|
| S4-01 | Diseñar tablas y migraciones de actividades y horarios | HU01 y SQLite | Datos existentes conservados |
| S4-02 | Formularios/API de tareas, entregas y exámenes | S4-01 | Crear, editar, borrar y consultar |
| S4-03 | Validar fechas: hoy/futuro, rechazar ayer al crear | S4-02 | Caso límite y regresión [#48](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/48) |
| S4-04 | Vincular exámenes a asignaturas propias | S4-02 | No admite asignatura de otra cuenta |
| S4-05 | Cuadrícula del horario y validación de solapes | S4-01 | Franjas coherentes y editables |
| S4-06 | Festivos y períodos no lectivos | S4-05 | Se excluyen según el modelo de horarios |
| S4-07 | Configurar dificultad y prioridad de materias | HU01 | Valores persistentes por asignatura |
| S4-08 | CRUD de temario por asignatura | HU01/HU23 | Temas por usuario y materia |
| S4-09 | Panel de recordatorios y antelación | S4-02 | Avisos basados en próximas fechas |
| S4-10 | Vista calendario semanal de siete días | HU06, HU05 | Sesiones horarias ordenadas |
| S4-11 | Tests de API, fechas, permisos y frontend | Todas | Regresión sin romper Sprints 2–3 |
| S4-12 | Revisión de documentación y entrega | Todas | Historias, README y evidencias coherentes |

##### Seguimiento y decisiones de alcance
- **To Do:** esquema, validaciones de fecha y reglas de relación con asignaturas.
- **In Progress:** desarrollo de actividades y horarios; prioridad y temario pueden trabajarse en paralelo una vez HU01 está estable.
- **In Review:** probar fechas límite, solapamientos, aislamiento de usuarios y errores de formularios.
- **Completed:** únicamente elementos que cumplan criterios y se hayan incorporado al incremento.

El calendario **HU07** depende del motor HU06: se visualiza una **vista previa**, no un historial individual de sesiones guardadas en SQLite. El motor y HU13 no deben contarse como parte duplicada de este sprint si se completaron fuera de su selección.

##### Riesgos y defectos relevantes
| Riesgo | Severidad | Respuesta |
|---|---|---|
| Introducir fechas pasadas | Alta | Test de ayer/hoy/mañana y validación backend |
| Solapar clases | Media | Comprobar intervalos y rechazar conflictos |
| Acceder a datos ajenos | Alta | Filtrar por `usuario_id` en servidor |
| Duplicar minutos del examen | Media | Examinar solo urgencia; objetivo de su asignatura |
| Vinculaciones huérfanas al borrar asignaturas | Alta | Revisar regla de integridad; riesgo registrado en RTF |

##### Review y resultados
El [README](../../README.md) documenta como finalizadas HU04, HU05, HU12, HU19 y HU26; HU07 queda pendiente y se arrastra expresamente al Sprint 5 según la Wiki. Se conserva esa distinción: **no se atribuye automáticamente HU07 a la versión exacta de cierre**. Las revisiones del Grupo 4 y 5 identificaron discrepancias en documentación, pruebas y reglas de borrado que precisan seguimiento.

**DoD:** validación en servidor, funcionamiento de la pantalla, pruebas de datos ajenos y límites, código en main y documentación actualizada. **Transición a Sprint 5:** revisar trazabilidad y calidad, completar núcleo de planificación y priorizar deuda técnica.

#### Sprint 5 — Sprint Backlog

 
**Periodo:** 17/11/2026–01/12/2026 · **Duración:** 2 semanas · **Estado:** Terminado  

##### Sprint Goal
Continuar con las HU de la aplicación, priorizando la **generación del plan semanal de estudio**, posible después de haber implementado funciones de asignaturas, horarios y actividades. Añadir personalización, accesibilidad visual y juegos breves, junto con pruebas y correcciones de funcionalidades anteriores.

##### Sprint Backlog acordado
| Orden de trabajo | HU | Issue | Estimación de ficha | Entregable / aceptación |
|---|---|---|---:|---|
| 1 | HU13 — Horas deseadas por asignatura | [#13](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/13) | 1 d | Guardar objetivo semanal en minutos por asignatura |
| 2 | HU06 — Generación automática del plan | [#6](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/6) | 3 d | Repartir sesiones y respetar restricciones y prioridades |
| 3 | HU07 — Calendario semanal (pendiente de Sprint 4) | [#7](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/7) | 2 d | Mostrar sesiones ordenadas por día/hora |
| 4 | HU16 — Perfil y preferencias de aprendizaje | [#16](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/16) | 2 d | Configuración personal por usuario |
| 5 | HU40 — Modo claro/oscuro | [#50](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/50) | 1 d | Elegir y conservar tema visual |
| 6 | HU41 — Aprovechar ancho del panel | [#51](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/51) | 0,5 d | Distribución adaptable de panel |
| 7 | HU44 — Ajedrez diario | [#54](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/54) | 2 d | Retos diarios y salida controlada si falla el proveedor |
| 8 | HU45 — Sudoku diario | [#56](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/56) | 1,5 d | Tablero diario y comprobación |
| 9 | HU46 — Juego 2048 | [#57](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/57) | 1 d | Partida interactiva durante descansos |
| 10 | HU47 — Simon | [#58](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/58) | 1 d | Secuencia de memoria comprobable |

**Total estimativo de fichas:** 15 días-esfuerzo, sujeto a integración, revisión y pruebas; no representa 15 días de calendario ni horas registradas. HU07 llega pendiente de Sprint 4 y no se suma como historia completada allí.

##### Desglose de tareas técnicas
| ID | Tarea | Relación | Verificación |
|---|---|---|---|
| S5-01 | Añadir objetivos de minutos semanales por materia y validarlos | HU13, HU01 | Altas y ediciones persistentes en SQLite |
| S5-02 | Obtener restricciones de horarios, descansos y actividades | HU06, HU05, HU11, HU04 | Entradas coherentes para el generador |
| S5-03 | Implementar algoritmo de reparto, urgencia y déficit | HU06, HU12, HU13 | Pruebas de límites, incompatibilidades y suma de minutos |
| S5-04 | Crear vista semanal de siete días en Inicio/Plan | HU07, HU06 | Horas y asignaturas visibles sin solaparse |
| S5-05 | Conservar parámetros y vista previa del plan en navegador | HU06/HU07 | `localStorage` por cuenta en ese navegador |
| S5-06 | Perfil, preferencias y personalización visual | HU16 | Carga y modificación de preferencias |
| S5-07 | Selector claro/oscuro y diseño adaptable | HU40/HU41 | Persistencia de preferencia y responsive |
| S5-08 | Integrar puzzles diarios de ajedrez y fallback | HU44 | Cinco problemas o reserva local |
| S5-09 | Implementar Sudoku con tablero diario y validación | HU45 | Entrada correcta/incorrecta controlada |
| S5-10 | Implementar mecánica 2048 y controles | HU46 | Combinaciones, puntuación, fin de juego |
| S5-11 | Implementar secuencias Simon y progreso | HU47 | Repetición y error detectados |
| S5-12 | Ejecutar pruebas de regresión; corregir integración | Todas | Tests backend y frontend reproducibles |
| S5-13 | Revisar HU, documentación, dependencias y observaciones RTF | Todas | Estados y evidencias trazables |

##### Plan de ejecución
1. Preparar HU13 y compatibilidad de datos para alimentar HU06.
2. Integrar restricciones del horario y actividades para generar planes válidos.
3. Completar HU07, arrastrada del Sprint 4, sin contarla dos veces.
4. Paralelizar personalización y minijuegos en bloques diferenciados, con pruebas.
5. Hacer integración y regresión, documentar cambios y comprobar las HU comprometidas.

###### Seguimiento Scrum
| Fase | Contenido | Control |
|---|---|---|
| To Do | Selección de 10 historias y desglose | Prioridad y dependencias visibles |
| In Progress | HU13/HU06/HU07 primero; otros bloques en paralelo | Commits frecuentes, avances compartidos |
| In Review | Tests, interfaz y consistencia entre módulos | Revisión de resultados y errores |
| Completed | Historias cuya aceptación se haya contrastado | Código y documentación enlazados |

La planificación de la Wiki señala mayor número de historias gracias a la experiencia adquirida y un esfuerzo por aplicar **TDD** y realizar commits más frecuentes (*commit intensive*). No se atribuye aquí a una persona concreta una tarea sin un registro de responsabilidad.

##### Sprint Review y alcance alcanzado
Según la Wiki, el sprint logró implementar el núcleo de generación y visualización del plan semanal y varias historias de personalización y juegos, con pruebas y ajustes a funcionalidades anteriores. También se trabajó en documentación y resolución de problemas de HU y RTF.

- HU06/HU07: bloqueo visual de horarios, reparto según objetivos y circunstancias, déficit horario y vista semanal.
- HU02: disponibilidad recurrente por día pendiente. Los bloqueos disponibles son por fecha.
- HU12/HU13: objetivos semanales, dificultad y prioridad integrados en el reparto.
- HU16: preferencias de aprendizaje y personalización de perfil/avatar.
- HU40/HU41: tema visual y aprovechamiento del espacio.
- HU44–HU47: minijuegos incluidos en el alcance del sprint.

**Limitaciones a registrar:** el plan permanece como vista previa en `localStorage`; no se gestionan sesiones individuales persistentes en SQLite (HU10/HU14/HU15). La API externa de ajedrez puede fallar; existe fallback. El [índice del backlog](../scrum/Indice-backlog.md), cuya foto es del 25/11, precede al cierre de Sprint 5 y contiene estados que deben revisarse frente a las fichas/Issues actuales.

##### Riesgos y control de calidad
| Riesgo | Medida |
|---|---|
| Objetivos superiores al tiempo disponible | Mostrar déficit, no inventar sesiones |
| Solapamientos horarios | Probar clases, bloqueos y descansos |
| Dependencia de API externa | Fallback o aviso controlado |
| Muchas HU para dos semanas | Integración temprana, prioridad del motor y commits pequeños |
| Estados de HU contradictorios | Contrastar issues, fichas y pruebas |
| RTF con defectos pendientes | Registrar hallazgo, cambio y evidencia sin cerrar por anticipado |

##### Definición de terminado y cierre
La verificación debe incluir criterios de aceptación, pruebas reproducibles, integración y documentación. La página de la Wiki declara **Sprint 5 terminado**; ese estado del sprint no equivale por sí solo a cerrar todas las incidencias o a afirmar que HU10/HU14/HU15 estén implementadas.

**Próximos pasos:** normalizar estados de Issues, corregir hallazgos de RTF y priorizar persistencia de sesiones, disponibilidad recurrente detallada y accesibilidad.

El [cierre del Sprint Final](Cierre-del-Sprint-Final.md) resume en una página lo planificado, lo entregado, lo que quedó fuera y lo aprendido, con las pruebas de HU27 y HU41.

[Volver al índice](#indice)

<a name="scrum8"></a>

### 2.8. Descripción del contenido del repositorio en GitHub

La rama `main` reúne el código del Planificador, sus pruebas y la documentación que entregamos. Para revisar el proyecto se puede empezar por la [carpeta de entrega final](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/tree/main/docs/entrega-final), donde está esta memoria junto con los documentos que la respaldan. La [wiki del proyecto](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki) permite seguir el trabajo en el orden en que lo organizamos por sprints. Para localizar la evidencia de una afirmación concreta, el punto de entrada más directo es el [índice de evidencias](Indice-de-evidencias.md).

#### Cómo ejecutar StudyPlan en local

**1. Preparar la carpeta.** En [Releases de GitHub](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/releases), elige la versión indicada en la entrega y descarga **Source code (zip)**. Descomprime el ZIP y abre una terminal en la carpeta que contiene `app.py` y `requirements.txt`. Para iniciar la aplicación solo hace falta **Python 3.10 o superior**; no hace falta instalar Node.js, abrir un IDE ni acceder a un servidor público.

**2. Instalar las dependencias e iniciar la aplicación.** Ejecuta el bloque de tu sistema. Las dos primeras líneas solo hacen falta la primera vez en esa carpeta.

**Windows (PowerShell)**

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

**macOS o Linux**

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python app.py
```

**3. Abrir la aplicación.** Cuando la terminal muestre `Running on http://127.0.0.1:5000`, deja la terminal abierta y entra en [http://127.0.0.1:5000](http://127.0.0.1:5000) desde el navegador del mismo ordenador. La primera vez, crea una cuenta de prueba desde el formulario de registro. La base SQLite se crea en esa carpeta al arrancar; no hacen falta credenciales del equipo ni una base de datos externa. Desde Inicio se puede abrir To-Dos, Asignaturas, Horario o el Plan de Estudio.

Para detener la aplicación pulsa **Ctrl+C** en la terminal. Si el puerto 5000 está ocupado, detén la otra instancia antes de volver a ejecutar el último comando. El [manual de instalación y uso](../tecnica/05-Manual-instalacion-y-uso.md) recoge instrucciones adicionales.

#### Documentos de la entrega final

| Qué se quiere consultar | Documento | Qué recoge |
| --- | --- | --- |
| Visión de conjunto | [Memoria final](Memoria%20Final.md) | Reúne la explicación del método Scrum, la gestión de riesgos, las revisiones técnicas, las estimaciones, las pruebas, el uso de IA y las aportaciones individuales. |
| Alcance del producto | [Historias de usuario](Historias-de-usuario.md) y [HU fuera de la entrega](HU-fuera-de-la-entrega.md) | El catálogo permite localizar una historia por identificador y consultar sus criterios y estado. El segundo documento explica qué quedó fuera y por qué. |
| Selección del trabajo | [Sprint plannings](Sprint%20plannings.md) y [Sprint backlogs](Sprint%20backlogs.md) | Los plannings recogen el objetivo y la selección de cada iteración. Los backlogs permiten consultar las historias y el trabajo previsto para alcanzarlo. |
| Resultado y aprendizaje | [Sprint reviews](Sprint%20reviews.md) y [Sprint retrospectives](Sprint%20retrospectives.md) | Las reviews permiten contrastar lo previsto con el incremento presentado. Las retrospectivas recogen dificultades de organización y acuerdos para el trabajo posterior. |
| Riesgos y estimaciones | [Gestión de riesgos](Gesti%C3%B3n%20de%20riesgos.md) y [reflexión sobre las estimaciones de los sprints 1 a 5](Reflexion-final-estimaciones-Sprints-1-a-5.md) | El primero identifica riesgos, prioridades y medidas de seguimiento. El segundo revisa cómo estimamos el esfuerzo y qué aprendimos del trabajo que pasó de un sprint al siguiente. |
| Código y pruebas | [Código y pruebas](04-Codigo-y-pruebas.md) | Explica cómo se eligieron los casos, qué partes de la aplicación ejercitan y hasta dónde llegan los resultados de cobertura. |
| Evidencias y versión de entrega | [Índice de evidencias](Indice-de-evidencias.md) y [verificación de la release](Verificacion-de-la-release.md) | El índice remite a los documentos y cambios que respaldan la memoria. La verificación identifica la versión probada, los resultados registrados y las comprobaciones pendientes para el cierre. |

#### Cómo contrastar una historia con la wiki

HU07, el calendario semanal, ilustra cómo leer los documentos juntos. Aparece entre las historias previstas en el [Sprint 4](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-4) y vuelve a aparecer en el [Sprint 5](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-5), cuando el calendario ya puede mostrar las sesiones del motor de planificación. Consultar el planning junto a la review permite distinguir en qué sprint se seleccionó la historia y en cuál se pudo demostrar el resultado. Para seguir otra funcionalidad se puede partir del [índice del backlog de la wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Indice-del-backlog), localizar su HU y abrir la issue enlazada en la ficha. La wiki también conserva la [gestión del riesgo](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Gesti%C3%B3n-del-riesgo) y la [reflexión sobre las estimaciones](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Reflexi%C3%B3n-Estimacion).

#### Cómo usamos las funciones de GitHub

**Issues.** Hay 55: 48 son historias de usuario, cinco son errores y las otras dos son un aviso al equipo y una mejora visual. Cuando una historia repetía otra, la cerrábamos como duplicada en vez de borrarla, para no perder el rastro. En [#34](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/34) y [#35](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/35) dejamos además un comentario con la prueba que demostraba el arreglo. Las asignamos a una persona sobre todo al principio, en seis historias; después el reparto se hizo hablando y no quedó escrito en la issue. Tampoco usamos etiquetas ni milestones, que nos habrían permitido filtrar por sprint.

**Projects.** El [tablero del equipo](https://github.com/users/Qpalmer45/projects/2) es privado. El [extracto público del tablero](Extracto-del-tablero.md) resume el estado y enlaza issues que puede consultar el profesorado. Sus columnas son `Product backlog`, `Sprint backlog`, `In Progress`, `In revision` y `Done`. El 14 de diciembre devolvimos HU02 y HU17 a `Product backlog` porque seguían abiertas. De las 48 historias, 18 quedan en esa columna y 30 en `Done` (21 terminadas y 9 absorbidas). Las issues nuevas se añadían solas y, al cerrar una, su tarjeta pasaba a la última columna. El resto de movimientos los hacíamos a mano. Yong Sheng, como Scrum Master, fue quien más tarjetas movió al empezar y al cerrar los sprints.

**Wiki.** Cada sprint tiene su página con el planning, la review y la retrospectiva, además de otra con su Sprint Backlog. También guardamos ahí los riesgos, el índice del backlog y las actas de las RTF. Al final pasamos lo importante a esta memoria, y la wiki queda como registro de lo que escribimos en su momento.

**Ramas y pull requests.** Aquí no cumplimos lo que habíamos escrito. La definición de «Terminado» habla de ramas y de revisión antes de integrar, pero trabajamos casi siempre directamente sobre `main`. Integramos una rama de Antonio el 29 de octubre y abrimos una sola [pull request](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/pull/30), que se cerró sin fusionar. Era más rápido, aunque nos dejó sin un sitio donde constara quién había revisado cada cambio, y así nos lo señalaron en las RTF.

**Etiquetas de versión.** Las etiquetas de Git `sprint-1` a `sprint-5` marcan el commit con el que cerró cada sprint. Las creamos después, entre el 30 de noviembre y el 8 de diciembre, para poder recuperar cada incremento tal como estaba.

#### Dónde comprobar el funcionamiento

El [README](../../README.md) explica cómo poner en marcha la aplicación. [app.py](../../app.py) es el punto de entrada de Flask, [backend](../../backend) reúne los módulos del servidor y [planificador.py](../../planificador.py) contiene la lógica de reparto de las sesiones. Para seguir una acción desde el navegador se pueden consultar las plantillas en [templates](../../templates) y el JavaScript y los estilos en [static](../../static). Los casos automatizados de Python y JavaScript están en [tests](../../tests), y la [documentación técnica](../tecnica) amplía la información sobre la aplicación y su API.

Los materiales de las revisiones técnicas se consultan también fuera de la carpeta de entrega final. En [docs](..) figuran las actas de las revisiones recibidas de los grupos [4](../rtf/Acta_RTF_Planificador_de_Estudios_Grupo-4.md) y [5](../rtf/Acta_RTF_Planificador_de_Estudios_Grupo-5.md), además de las guías de corrección. La carpeta [rtf](../rtf) reúne los informes de revisión y el [registro de seguimiento](../rtf/Seguimiento.md), donde se puede comprobar el estado de cada hallazgo.

[Volver al índice](#indice)

<a name="sec3"></a>

## 3. Otras tareas de gestión del proyecto

[Volver al índice](#indice)

<a name="riesgos"></a>

### 3.1. Gestión de riesgos

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Gesti%C3%B3n-del-riesgo)

Documento de Gestión de Riesgos: Proyecto "Planificador de Estudios"
**Asignatura:** Ingeniería del Software I (IS1) - UCM
**Metodología:** Scrum (Sprints de 2 semanas)

---

#### 1. Introducción
El presente documento define la **estrategia proactiva** de gestión de riesgos para el proyecto "Planificador de Estudios". Basándonos en las directrices de Boehm y la taxonomía del SEI, el objetivo es evitar desastres en el desarrollo mediante la identificación, análisis, priorización y control de los riesgos antes de que los trabajos técnicos estén demasiado avanzados. 

Dado que el proyecto utiliza Scrum, la monitorización de estos riesgos se integrará de forma natural en los eventos propios del marco de trabajo (Sprint Planning, Daily Scrum y Sprint Retrospective).

---

#### 2. Identificación del Riesgo
Se han identificado los siguientes elementos de riesgo específicos que podrían comprometer el éxito del proyecto. Se han clasificado según su naturaleza (Proyecto, Técnicos, Negocio/Académico):

##### Riesgos del Proyecto
*   **[R1] Subestimación del tiempo de desarrollo:** Al tener Sprints de solo dos semanas y no tener experiencia previa, es altamente probable que las historias de usuario elegidas para desarrollar en un Sprint no puedan terminarse o las planificaciones y estimaciones de tiempo sean erróneas.
*   **[R2] Falta de disponibilidad del equipo:** Bajas por enfermedad o solapamiento con épocas de exámenes parciales en la UCM, reduciendo la capacidad del equipo (5 personas).
*   **[R3] Conflictos de control de versiones:** Pérdida de trabajo o retrasos severos debido a una mala gestión de ramas y *merges* en GitHub por falta de coordinación.

##### Riesgos Técnicos
*   **[R4] Inexperiencia con el stack tecnológico / Cambio de tecnologías:** El equipo tuvo que aprender a trabajar con Flask, Python y SQLite. La falta de fluidez del equipo con este nuevo entorno puede generar código ineficiente o retrasos.
*   **[R5] Complejidad del algoritmo de priorización:** El algoritmo que debe calcular los horarios de estudio automáticos teniendo en cuenta clases, entregas y disponibilidad puede ser más difícil de construir y verificar de lo esperado.
*   **[R6] Integración inestable:** Dificultades al conectar de manera fluida el frontend (HTML/CSS/JS) con el backend (Flask) y la persistencia de datos (SQLite).
*   **[R7] Corriente continua de cambios en requisitos:** Ajustes continuos en la definición de qué debe tener el planificador por falta de claridad inicial o por cambios indicados por la docencia.
*   **[R8] Rendimiento de la aplicación:** La base de datos no es capaz de procesar la recarga del calendario semanal con suficiente velocidad si el usuario realiza múltiples modificaciones seguidas.

##### Riesgos de Negocio (Contexto Académico)
*   **[R9] Producto no acorde a la rúbrica (Riesgo de estrategia):** Entregar un producto que funciona, pero que no cumple con los criterios obligatorios de evaluación de la asignatura de Ingeniería del Software I.
*   **[R10] Abandono de un miembro clave:** Que uno de los estudiantes del grupo abandone la asignatura y, por tanto, el proyecto, descompensando el esfuerzo del resto.

---

#### 3. Análisis del Riesgo
Se ha estimado la probabilidad de que el riesgo se haga real y la gravedad de sus consecuencias (impacto en tiempo, nota o funcionalidad) utilizando la matriz y los niveles de riesgo de SQAS-SEI. Junto al nivel cualitativo se indica la exposición P × C con una escala de 1 a 5 para cada eje.

| ID | Riesgo | Probabilidad (P) | Gravedad (C) | P × C | Nivel de Riesgo |
|:---|:---|:---|:---|:---:|:---:|
| **R5** | Complejidad del algoritmo | Probable (4) | Crítico (4) | 16 | **IN** (Intolerable) |
| **R1** | Subestimación de tiempos (Sprints cortos) | Frecuente (5) | Serio (3) | 15 | **H** (Alto) |
| **R2** | Falta disponibilidad por exámenes | Probable (4) | Serio (3) | 12 | **H** (Alto) |
| **R4** | Cambio a Flask / Inexperiencia técnica | Probable (4) | Serio (3) | 12 | **H** (Alto) |
| **R9** | Producto no acorde a rúbrica de evaluación | Remoto (2) | Catastrófico (5) | 10 | **H** (Alto) |
| **R7** | Cambios continuos en requisitos | Ocasional (3) | Serio (3) | 9 | **M** (Medio) |
| **R10**| Abandono de miembro del equipo | Remoto (2) | Crítico (4) | 8 | **M** (Medio) |
| **R6** | Dificultades integración Front/Back | Ocasional (3) | Menor (2) | 6 | **L** (Bajo) |
| **R3** | Conflictos en GitHub | Ocasional (3) | Menor (2) | 6 | **L** (Bajo) |
| **R8** | Bajo rendimiento del calendario | Remoto (2) | Insignificante (1) | 2 | **T** (Tolerable) |

*(Probabilidad: Frecuente 5, Probable 4, Ocasional 3, Remoto 2, Improbable 1. Gravedad: Catastrófico 5, Crítico 4, Serio 3, Menor 2, Insignificante 1. El nivel cualitativo sale de la matriz SQAS-SEI; la cifra P × C solo sirve para ordenar dentro de cada nivel.)*

*Corrección tras las RTF (G4 M-04, G5 29 y 30): R10 aparecía como L; con su fila (Remoto) y columna (Crítico) de la matriz le corresponde M.*

---

La valoración inicial nos sirvió para decidir dónde emplear el tiempo. En R1, pasar HU01 y HU23 al Sprint 3 nos dio una medida concreta del coste de estimar por debajo del trabajo real. R2 tenía la misma consecuencia sobre el calendario, pero otra causa: en semanas de parciales disponíamos de menos horas aunque una historia estuviera bien estimada. En R4, aprender a conectar la pantalla, Flask y SQLite afectaba a varias historias a la vez. A R5 le dimos la mayor prioridad técnica porque un reparto erróneo de los minutos compromete el objetivo principal del Planificador, incluso si el calendario se dibuja correctamente. R9 recibió la mayor gravedad por otro motivo: una entrega que funciona puede dejar sin acreditar todo un apartado obligatorio de la asignatura.

Para los otros cinco riesgos acordamos una prioridad menor en la matriz. Esta es la respuesta prevista si aparece alguno durante la preparación de la entrega.

| Riesgo | Por qué le dimos ese impacto | Qué comprobar y cómo responder |
|---|---|---|
| R3 · Conflictos en GitHub | Un cambio solapado suele costar una nueva integración. El historial permite recuperar lo que había antes. | Si dos cambios afectan al mismo fichero, comparar las dos versiones con quienes las hicieron. Tras integrarlas, comprobar que se conservan ambos cambios y repetir las pruebas afectadas. |
| R6 · Integración entre la interfaz y Flask | Una diferencia en un campo o una respuesta puede bloquear una operación concreta aunque el resto de la aplicación siga funcionando. | Si la pantalla da por guardado algo que desaparece al recargar, repetir la operación desde la interfaz, revisar la respuesta de Flask y consultar el dato guardado. Corregir el punto de desacuerdo y cubrir ese recorrido con una prueba. |
| R7 · Cambios de requisitos | Cambiar un criterio después de empezar puede obligar a rehacer la ficha, el código y las pruebas. En HU27, por ejemplo, incorporar la búsqueda cambió lo que faltaba para completar la historia. | El Product Owner concreta el nuevo criterio con el equipo. Se actualizan la ficha y el backlog y se deja por escrito qué parte está entregada y cuál pasa a un sprint posterior. |
| R8 · Lentitud del calendario | Estimamos un impacto bajo para una demora ocasional al actualizar una semana. El registro del Sprint 5 dejó pendiente medirla. Si impide utilizar el calendario, esa valoración debe revisarse. | Si la espera se repite, anotar con qué datos ocurre y medir por separado cuánto tarda en generarse el plan y cuánto tarda en mostrarse. Repetir el mismo caso después del ajuste. |
| R10 · Salida de un integrante | La salida de quien conoce mejor un módulo comprometería tanto el desarrollo como su comprobación. El equipo conserva el código, pero otra persona necesitaría tiempo para retomarlo. | Si alguien deja el proyecto, identificar con el Scrum Master las tareas que quedan sin cubrir. Reasignar primero las que bloquean la entrega y dejar en sus issues el último cambio probado y el siguiente paso. |

#### 4. Priorización del Riesgo
El equipo dedica un plan de acción detallado a los riesgos de nivel intolerable (IN) o alto (H). Los riesgos medios, bajos y tolerables se mantienen bajo seguimiento. Con este corte, la matriz, la lista priorizada y el plan de acción coinciden en cinco riesgos: R5, R1, R2, R4 y R9.

**Lista priorizada de riesgos a gestionar (5 riesgos: uno IN y cuatro H):**
1. **[R5]** Complejidad del algoritmo de priorización (Nivel IN).
2. **[R1]** Subestimación de tiempos en Sprints (Nivel H).
3. **[R4]** Inexperiencia técnica por cambio a Flask (Nivel H).
4. **[R2]** Falta de disponibilidad del equipo (Nivel H).
5. **[R9]** Producto no acorde a la rúbrica (Nivel H).

---

#### 5. Plan de Reducción, Supervisión y Gestión del Riesgo (RSGR)
A continuación, se detalla el plan de acción para los cinco riesgos priorizados en la sección 4. Para cada riesgo recogimos las medidas preventivas y la alternativa prevista si llegaba a materializarse.

##### 5.1 Riesgo 1: [R5] Complejidad del algoritmo de priorización (IN)
*   **5.1.1 Reducción:** El plan inicial preveía un prototipo por etapas. Se comenzará en el Sprint 2 con un algoritmo "ficticio" o de reglas extremadamente simples. Solo se añadirá complejidad matemática en los últimos sprints cuando la base de la app esté estable. 
*   **5.1.2 Supervisión:** El *Product Owner* verificará en cada *Sprint Review* si los resultados arrojados por el algoritmo son válidos. En la *Daily Scrum* se preguntará explícitamente si hay bloqueos en esta lógica.
*   **5.1.3 Gestión (Contingencia):** Si para el penúltimo Sprint el algoritmo sigue sin funcionar correctamente, se "asumirá y degradará" el riesgo: el sistema pasará a permitir únicamente que el usuario asigne sus horas manualmente en bloques predefinidos, eliminando la automatización pero asegurando un producto entregable y funcional.

##### 5.2 Riesgo 2: [R1] Subestimación de tiempos en Sprints cortos (H)
*   **5.2.1 Reducción:** Revisión del alcance antes de comprometer las historias. Aplicación estricta del concepto de Producto Mínimo Viable (MVP). Las Historias de Usuario (ej. *Como estudiante, quiero ingresar mis clases...*) se dividirán en subtareas de máximo 1-2 días de esfuerzo.
*   **5.2.2 Supervisión:** Monitoreo activo del trabajo en curso usando el tablero de GitHub Projects (Kanban integrado). El Scrum Master velará por limitar el *Work In Progress (WIP)* para evitar cuellos de botella diarios.
*   **5.2.3 Gestión (Contingencia):** Si al cierre del Sprint 3 se constata que la velocidad del equipo es muy inferior a la estimada, el *Product Owner* reordenará y eliminará Historias de Usuario del *Product Backlog* que aporten menor valor, negociando el alcance final.

##### 5.3 Riesgo 3: [R4] Inexperiencia técnica con Flask/Python (H)
*   **5.3.1 Reducción:** Sesiones de "Programación en pareja" (Pair Programming, técnica extrema) entre el miembro con más conocimientos de Python y los que tengan menos. Inversión del Sprint 1 para realizar tutoriales y un "Hello World" con Base de Datos en lugar de desarrollar *features* complejas.
*   **5.3.2 Supervisión:** En las revisiones de código previas a aprobar *Pull Requests* en GitHub. El Scrum Master verificará en las *Sprint Retrospectives* el nivel de confort del equipo con las herramientas.
*   **5.3.3 Gestión (Contingencia):** Si Flask resulta inabarcable en el marco de tiempo, se evitará el riesgo simplificando la arquitectura técnica: se eliminará el backend complejo y se utilizará *LocalStorage* en el navegador o un backend genérico "BaaS" muy básico solo para poder pasar la evaluación.

##### 5.4 Riesgo 4: [R2] Falta de disponibilidad del equipo (H).
* **5.4.1 Reducción:** Mantener un **Calendario Global del Equipo** donde cada miembro registre con 2 semanas de antelación las fechas clave de exámenes o entregas universitarias y reducir la capacidad planificada en las reuniones de *Sprint Planning* de aquellas semanas de alta carga académica externa.
* **5.4.2 Supervisión (Métricas y alertas):**
  * Preguntar explícitamente en el *Sprint Planning*: *"¿Cuál es la disponibilidad real de cada miembro en horas para esta semana?"*.
  * Detectar impedimentos de disponibilidad personal durante las reuniones diarias (*Daily Scrum*).
* **5.4.3 Gestión (Plan de contingencia):**
  * Redistribuir las tareas pendientes del miembro afectado entre el resto del equipo o cambiar la carga de un sprint a otro momento con mayor tiempo libre para todos los miembros.

##### 5.5 Riesgo 5: [R9] Producto no acorde a la rúbrica (H)
*   **5.5.1 Señal de alerta:** una RTF, la corrección de un sprint o el feedback en clase indica que falta algo que pide la guía de entrega.
*   **5.5.2 Reducción:** en cada *Sprint Review* se repasa la guía de entrega del sprint y se comprueba que cada punto tiene su documento o su enlace. Los hallazgos de las RTF se registran en [Seguimiento de las RTF](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/main/docs/rtf/Seguimiento.md) con responsable y evidencia.
*   **5.5.3 Supervisión:** el *Scrum Master* revisa en la *Sprint Retrospective* qué hallazgos siguen abiertos.
*   **5.5.4 Responsable:** *Scrum Master*, con el apoyo del *Product Owner* para lo que afecte al backlog.
*   **5.5.5 Gestión (Contingencia):** si a una semana de la entrega quedan puntos sin cubrir, el siguiente sprint prioriza esas correcciones sobre funcionalidad nueva; lo que no dé tiempo a corregir se justifica en la memoria con su motivo.

---

#### 6. Monitorización de Riesgos dentro del Marco Scrum
Para asegurar que este documento no quede en el olvido, la monitorización y actualización continua se intentarán aplicar según la metodología ágil:

*   **Sprint Planning:** Antes de comprometer el *Sprint Backlog*, el equipo revisará brevemente la tabla de riesgos para asegurar que no se están asumiendo tareas que detonen de golpe los riesgos IN o H.
*   **Daily Scrum:** Se utilizarán las reuniones para comprobar que no existen problemas relacionados a los riesgos mencionados y en su caso, aplicar o buscar soluciones.
*   **Sprint Retrospective:** Se reservarán los últimos 10 minutos para evaluar si la probabilidad o las consecuencias de los riesgos documentados han subido o bajado. Si se detectan nuevos, se actualizará el Plan RSGR.

#### 7. Seguimiento de los Riesgos por Sprint

Reconstruimos el seguimiento de riesgos a partir de las revisiones, retrospectivas, planificaciones y evidencias del repositorio. Cuando las fuentes no identifican a la persona que tomó una decisión, registramos la actuación del equipo sin atribuirla a un integrante concreto.

##### Sprint 1 (18/09/2026 - 02/10/2026)  

###### Identificación y seguimiento de riesgos

- **R1 - Subestimación del tiempo:** Se observó un ritmo de trabajo inicialmente lento, concentrándose parte de las tareas en la segunda mitad del Sprint.
- **R3 - Control de versiones:** Se detectaron dificultades iniciales en el manejo de las herramientas de GitHub
- **R7 - Cambios en requisitos:** Se identificaron dependencias y solapamientos entre distintas historias de usuario.
- **R9 - Adecuación a la evaluación:** Se identificó la necesidad de adaptar la documentación y la organización del proyecto a la metodología Scrum.

###### Medidas de mitigación y evolución

- Se estableció el Product Backlog inicial mediante Issues de GitHub.
- Se configuró el tablero de seguimiento del trabajo.
- Se definieron criterios de aceptación para las historias de usuario.
- Se identificó la necesidad de distribuir mejor las tareas durante los siguientes Sprints.

**Evaluación al cierre:** Se alcanzaron los objetivos de planificación inicial. Los riesgos R1 y R7 permanecen activos, mientras que R3 comienza a mitigarse mediante la familiarización con GitHub.

##### Sprint 2 (02/10/2026 - 20/10/2026)

###### Identificación y seguimiento de riesgos

- **R1 - Subestimación del tiempo:** El tiempo necesario para desarrollar las historias de usuario fue superior al estimado inicialmente. HU01 y HU23 quedaron pendientes de finalizar.
- **R4 - Inexperiencia tecnológica:** La falta de experiencia con Python, Flask, JavaScript y SQLite dificultó el desarrollo inicial.
- **R6 - Integración Frontend/Backend:** La comunicación entre las interfaces, el servidor y la base de datos supuso una dificultad técnica durante la puesta en marcha.
- **R7 - Cambios en requisitos:** Se concretó el alcance de las funcionalidades iniciales conforme avanzaba el desarrollo.

###### Medidas de mitigación y evolución

- Se consolidó la elección de Flask, Python, SQLite, HTML, CSS y JavaScript como tecnologías del proyecto.
- Se completó la integración inicial entre el frontend, el backend y la base de datos.
- Se finalizaron las historias HU20, HU21 y HU27.
- Se trasladaron las historias HU01 y HU23 al siguiente Sprint.
- Se propuso mejorar las estimaciones y la comprensión del código desarrollado con asistencia de IA.

**Evaluación al cierre:** R1 y R4 se materializaron parcialmente, provocando retrasos en el desarrollo. R6 se mitigó mediante la integración funcional de los componentes. Se mantiene la supervisión de estos riesgos en el siguiente Sprint.

##### Sprint 3 (20/10/2026 - 03/11/2026)

###### Identificación y seguimiento de riesgos

- **R1 - Subestimación del tiempo:** La incorporación de pruebas unitarias aumentó la carga de trabajo inicialmente prevista.
- **R2 - Disponibilidad del equipo:** La proximidad de los exámenes universitarios condicionó la capacidad del equipo.
- **R4 - Inexperiencia tecnológica:** Fue necesario adquirir conocimientos sobre unittest, Jest y Test Driven Development (TDD).
- **R9 - Adecuación a la evaluación:** Se identificó la necesidad de mejorar las pruebas automatizadas y completar documentación conforme al feedback recibido en clase. 

###### Medidas de mitigación y evolución

- Se redujo el Sprint Backlog para ajustarlo a la disponibilidad real del equipo.
- Se finalizaron las historias HU01 y HU23, pendientes del Sprint anterior.
- Se incorporaron pruebas unitarias tanto para el frontend como para el backend.
- Se mejoraron los comentarios del código y la documentación existente.
- Se planteó continuar utilizando TDD en las siguientes funcionalidades.

**Evaluación al cierre:** Los riesgos R1, R2 y R4 fueron mitigados parcialmente mediante una planificación más realista y la reducción del alcance. R9 disminuyó gracias a la incorporación de pruebas y mejoras documentales. Se completaron los objetivos del Sprint.

##### Sprint 4 (03/11/2026 - 17/11/2026)

###### Identificación y seguimiento de riesgos

- **R1 - Subestimación del tiempo:** Las tareas relacionadas con la implementación del horario de clases consumieron más tiempo del previsto, quedando HU07 pendiente.
- **R5 - Complejidad del algoritmo de priorización:** Se identificó la necesidad de consolidar las funcionalidades de gestión académica antes de desarrollar la generación automática del plan.
- **R6 - Integración Frontend/Backend:** La incorporación de nuevas funcionalidades requirió cambios coordinados en la interfaz, la API y la base de datos.
- **R7 - Cambios en requisitos:** Se detectaron dependencias entre la gestión del horario de clases y la implementación del calendario semanal.
###### Medidas de mitigación y evolución

- Se priorizó la finalización del horario de clases (HU05) frente al desarrollo simultáneo del calendario semanal.
- Se completaron HU04, HU05, HU12, HU19 y HU26.
- Se incorporaron validaciones de datos y pruebas unitarias para las nuevas funcionalidades.
- Se corrigió la incidencia #48, relacionada con la introducción de fechas límite anteriores al día actual.
- Se trasladó HU07 al Sprint 5 para completar las funcionalidades necesarias antes de generar automáticamente el plan de estudio.

**Evaluación al cierre:** R1 volvió a materializarse parcialmente, provocando el aplazamiento de una historia de usuario. R6 se mitigó mediante las validaciones y pruebas incorporadas. R5 permanece como riesgo prioritario de cara al siguiente Sprint.

##### Sprint 5 (17/11/2026 - 01/12/2026)  

###### Identificación y seguimiento de riesgos

- **R5 - Complejidad del algoritmo de priorización:** Se materializaron dificultades para distribuir las horas disponibles considerando objetivos semanales, prioridades, dificultad, exámenes y entregas.
- **R6 - Integración Frontend/Backend:** Se detectaron inconsistencias visuales y problemas de integración de determinadas funcionalidades con el modo oscuro.
- **R7 - Cambios en requisitos:** La revisión de las historias de usuario permitió detectar solapamientos, dependencias y criterios de aceptación mejorables.
- **R9 - Adecuación a la evaluación:** Las Revisiones Técnicas Formales pusieron de manifiesto aspectos del código, documentación y gestión que debían corregirse.
- **R1 - Subestimación del tiempo:** Las tareas derivadas de las RTF añadieron carga de trabajo y dificultaron la coordinación con otros grupos.

###### Medidas de mitigación y evolución

- Se implementó el algoritmo de generación automática del plan de estudio mediante un desarrollo incremental.
- Se ampliaron las pruebas unitarias para comprobar la distribución de horas, prioridades, objetivos semanales y restricciones horarias.
- Se completó HU07, pendiente del Sprint anterior.
- Se revisaron las historias de usuario conforme a los criterios INVEST, identificando duplicidades y dependencias innecesarias.
- Se realizaron Revisiones Técnicas Formales y se documentaron sus hallazgos y propuestas de corrección.
- Se incrementó la frecuencia de los commits para facilitar el seguimiento de los cambios.

**Evaluación al cierre:** R5 se considera mitigado parcialmente tras la implementación del planificador y sus pruebas, aunque requiere supervisión ante futuras modificaciones. R7 y R9 disminuyen gracias a la revisión documental y las RTF. R1 permanece bajo seguimiento hasta la entrega final.

###### Estado general de los riesgos tras el Sprint 5

| Riesgo | Estado | Observaciones |
|---|---|---|
| R1 | Parcialmente mitigado | Mejora de las estimaciones y de la planificación. |
| R2 | Bajo seguimiento | Adaptación de la carga de trabajo a los exámenes. |
| R3 | Parcialmente mitigado | Mayor familiaridad con GitHub y frecuencia de commits. |
| R4 | Parcialmente mitigado | Mayor dominio de las tecnologías seleccionadas. |
| R5 | Parcialmente mitigado | Algoritmo implementado y respaldado por pruebas. |
| R6 | Parcialmente mitigado | Integración funcional y corrección de incidencias. |
| R7 | Parcialmente mitigado | Revisión del backlog mediante criterios INVEST. |
| R8 | Bajo seguimiento | Pendiente de una evaluación específica de rendimiento. |
| R9 | Parcialmente mitigado | RTF, pruebas y mejoras de la documentación. |
| R10 | No materializado según los registros | Se mantiene la supervisión de la disponibilidad del equipo. |

##### Sprint Final · Seguimiento a 12 de diciembre de 2026

Durante la preparación de la entrega pudimos comprobar dos riesgos con casos concretos. Para R5, una prueba plantea una demanda de 600 minutos y una disponibilidad de 420. El resultado tiene que conservar los dos valores que importan al estudiante: 420 minutos asignados y 180 que siguen sin caber. Si cambiamos el reparto, ese ejemplo permite detectar que se han perdido minutos aunque la semana siga apareciendo en pantalla. [Pruebas del reparto de horas](../../tests/test_reparto_horas.py)

Para R6, el hallazgo G5-04 nos llevó a comprobar qué pasaba con las actividades al borrar una asignatura. Con un examen asociado se rechazó el borrado. Sin examen, se pudo borrar la asignatura y se conservaron la tarea y la entrega. La comprobación se hizo sobre una copia de SQLite con datos ficticios. Para R9 quedó verificada la corrección de la matriz de riesgos. En el cambio de G5-08 aceptamos el riesgo de integrarlo directamente tras ejecutar las pruebas de objetivos, reparto y visualización. Registramos esta excepción a la revisión por pares en G4-G-01 y G5-14. [Seguimiento de las RTF](../rtf/Seguimiento.md)

A esta fecha, R8 sigue sin una medición específica de rendimiento y en el seguimiento de R10 no consta la salida de ningún integrante. La comprobación de la versión que se publique y el resultado de la revisión entre compañeros corresponden al cierre del sprint. [Verificación de la release](Verificacion-de-la-release.md)

[Volver al índice](#indice)

<a name="revisiones"></a>

### 3.2. Revisiones técnicas formales

La documentación distingue las RTF que realizamos a otros equipos (Buscador de Sombras y la revisión documental de UniMovil) y las dos que recibimos sobre el Planificador (grupos 4 y 5). El [índice de RTF](../rtf/README.md) reúne los documentos disponibles y el [seguimiento de hallazgos](../rtf/Seguimiento.md) registra las respuestas, las evidencias y los estados.

#### RTF que realizamos

**Buscador de Sombras (27/11).** Antonio Bucciarelli, Pablo Hernández y Andrés Fernández revisaron la wiki en `8aa0a71` y el repositorio en `88f5234`. Contrastaron las historias y sus criterios de aceptación con las issues y el código, y comprobaron si los cierres de sprint y la gestión de riesgos estaban respaldados por evidencias. Fue una revisión documental y de código: no se repitieron las pruebas del otro equipo. El [informe](../rtf/Informe_RTF_Buscador_de_Sombras.pdf) recoge un hallazgo crítico, diez moderados y uno leve, y propone aceptar la documentación con modificaciones. No se llegó a acordar una reunión de devolución con el equipo revisado. Por eso se conserva el informe escrito y no hay acta de reunión.

##### RTF documental de UniMovil

El 30 de noviembre, Joaquín Palmer actuó como jefe de revisión y registrador, y Yong Sheng Zhou Zhou como revisor. Sobre `cf29c17` contrastamos los planes y cierres de los sprints 1–9 con las historias, la matriz de trazabilidad y el registro de riesgos. No repetimos las pruebas de integración ni en dispositivos.

- [Informe de la RTF documental](../rtf/RTF_UniMovil_Revision_Documental.pdf): seis hallazgos y propuesta de aceptar con modificaciones.
- [Acta de la reunión](../rtf/Acta_RTF_UniMovil_Revision_Documental.md): aceptación con cambios y seis acciones acordadas.

UniMovil incorporó las correcciones y documentó su verificación en el [PR #91](https://github.com/ddavid07/UniMovil/pull/91). Con esa verificación se dio por finalizada la revisión.

#### RTF que recibimos y acciones correctivas

**Grupo 4.** Están el [informe recibido](../Informe-RTF-Planificador-de-Estudios.pdf) y el [acta de la reunión del 30/11](../rtf/Acta_RTF_Planificador_de_Estudios_Grupo-4.md). (Falta confirmar y adjuntar la versión firmada del acta, si existe; la copia disponible indica que la firma quedó pendiente.)

**Grupo 5 (22/11; contraste y reunión del 30/11).** Ya está incorporado el [informe original](../rtf/Informe_RTF_Planificador_de_Estudios_Grupo-5.pdf), emitido por el Grupo RENFE-IS-1 sobre el commit `4e14f3a` y la wiki a 17/11. Registra 31 hallazgos (1 crítico, 14 importantes y 16 leves) y recomienda rechazar esa versión y repetir una revisión breve de los problemas críticos e importantes una vez corregidos. El informe deja pendientes los datos de jefatura, registro, fecha y duración de la reunión. El [acta del 30/11](../rtf/Acta_RTF_Planificador_de_Estudios_Grupo-5.md) documenta las respuestas del equipo al contrastar la versión `1654226`, pero sigue siendo un borrador con posturas pendientes de ratificación y sin firmas. La [guía de correcciones](../rtf/guias/Guia-correcciones-RTF-Planificador_Grupo-5.md) detalla las acciones y comprobaciones. Falta confirmar si existe un acta definitiva y ratificada e incorporarla si se cerró.

En el [registro de seguimiento](../rtf/Seguimiento.md) dejamos por escrito qué se corrigió, con qué prueba se comprobó y qué queda pendiente. Por ejemplo, cerramos las incidencias [#34](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/34) y [#35](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/35) con el commit y la prueba de cada una. También verificamos en una copia de SQLite que, al borrar una asignatura, no se pierden sus tareas y entregas (G5-04). Para G5-08 fijamos el objetivo semanal como reserva. Con una única asignatura y un objetivo de 95 minutos, el plan asignó 1.655 minutos en una semana amplia y 60 en una semana con una hora disponible. En el segundo caso comunicó un déficit de 35 minutos. La vista del plan muestra el objetivo y los minutos asignados a cada materia e indica el tiempo adicional cuando supera la reserva. Integramos esta mejora tras superar 23 pruebas Python y 19 de Jest. El seguimiento recoge la excepción a la revisión por pares (G4-G-01/G5-14).

**Cierre del 15 de diciembre.** De las 50 entradas, 40 se verificaron, 5 se justificaron con evidencia y 5 se cerraron por excepción o contraste. El Product Owner comunicó que los cinco integrantes habían confirmado sus fichas (G4-L-09 y G5-15). Se cerraron por su bajo impacto residual G4-M-07 y G5-29. La autoría de dos decisiones históricas sigue sin determinarse. El [seguimiento de las RTF](../rtf/Seguimiento.md) recoge cada decisión.

Los [seis controles sobre la versión candidata](Contraste-RTF.md) se superaron en `0c373bf`, con 219 pruebas de Python, 175 de Jest y una cobertura de Python del 93,98 %. La verificación del ZIP oficial permanece en la lista de entrega.

[Volver al índice](#indice)

<a name="sec4"></a>

## 4. Reflexión sobre las estimaciones

### 4.1. Cómo se realizaron las estimaciones iniciales

Al elaborar el Product Backlog inicial, el equipo asignó a cada Historia de Usuario una estimación expresada en **días**, acompañada de una breve justificación cualitativa. Las fichas no distinguían de forma sistemática entre duración calendario y esfuerzo efectivo en personas-hora. Además, no existía información histórica sobre la velocidad del equipo ni un registro previo del tiempo que costaban tareas similares.

Las estimaciones presentaban por ello las siguientes limitaciones:

- Se trataban como valores únicos y deterministas, sin estimaciones optimista, probable y pesimista.
- Se solía valorar principalmente el tiempo de codificación y no el análisis, el diseño de integración, las pruebas, la depuración, la documentación y las revisiones.
- Varias historias eran demasiado amplias o contenían dependencias implícitas.
- No se registró el esfuerzo real con la misma unidad utilizada al estimar.
- No se dejó explícitamente constancia de la capacidad disponible de cada integrante ni de un margen para integración e incertidumbre.

Por estas razones, una cifra como `2 días` no podía interpretarse como dos jornadas de ocho horas ni compararse directamente con el tiempo real dedicado al desarrollo.

### 4.2. Consecuencias observadas

La principal consecuencia fue que el trabajo comprometido no siempre pudo cerrarse bajo los criterios de terminado dentro del mismo sprint:

| Sprint | Selección | Resultado verificable | Lectura sobre la estimación |
|---|---|---|---|
| 1 | Definición del producto y del backlog | Sin funcionalidad comparable seleccionada para cerrar | No permite comparar estimación con resultado |
| 2 | HU01, HU20, HU21, HU23 y HU27 | HU20, HU21 y HU27 terminadas; HU01 y HU23 arrastradas | El alcance quedó excesivo respecto a la capacidad disponible y los costes reales de integración |
| 3 | HU01, HU23 y pruebas | Las dos HU terminadas y ampliada la cobertura de pruebas | El ámbito reducido permitió cerrar el arrastre y dedicar esfuerzo a calidad |
| 4 | HU04, HU05, HU07, HU12, HU19 y HU26 | Cinco historias terminadas; HU07 pasó al Sprint 5 | La dependencia entre el calendario y el horario y el motor consumió margen no previsto |
| 5 | Diez HU seleccionadas, con una estimación conjunta de 15 días | El motor y el calendario, junto con personalización y juegos, pudieron demostrarse en la review | La estimación seguía expresada en días; no permite calcular la desviación real |

El porcentaje de HU cerradas no sirve por sí solo para calcular el error de estimación. Las historias tienen tamaños y dependencias distintas, y una no aporta necesariamente el mismo esfuerzo que otra. Tampoco se dispone de horas reales por historia. Por tanto, no podemos afirmar cuánto se desviaron individualmente las estimaciones ni atribuir cada retraso exclusivamente a una mala estimación.

Sí se puede relacionar la evolución con varios problemas conocidos: integración entre frontend y backend, cambio de tecnologías, casos límite de la lógica de planificación, pruebas de regresión, correcciones surgidas de las RTF y refinamiento documental.

### 4.3. Factores que hicieron insuficiente la estimación inicial

**Confusión entre esfuerzo y duración.**  
Una estimación en días no indicaba cuántas horas-persona estaban disponibles ni si los días eran laborables, naturales o de dedicación parcial. En un proyecto universitario, además, las horas disponibles competían con otras asignaturas y exámenes.

**Omisión de actividades incluidas en el DoD.**  
La estimación tendedió a centrarse en escribir el código funcional. Sin embargo, una historia cerrada requería integración, validaciones, persistencia, pruebas, revisión, corrección de regresiones y documentación.

**Complejidad oculta e incertidumbre técnica.**  
La generación del plan de estudio no era una operación aislada. Dependía de asignaturas, objetivos, actividades, clases, periodos no lectivos, bloqueos puntuales, prioridad, dificultad, descansos y proximidad de exámenes. La edición manual y el seguimiento posterior habrían añadido persistencia de sesiones, estados y replanificación. Esta complejidad no estaba reflejada en una estimación inicial sencilla.

**Dependencias e historias solapadas.**  
El refinamiento posterior con INVEST permitió detectar duplicados y dependencias. Ejemplos son la absorción de HU03 en HU04, la unión de varias historias de estadísticas y distintas propuestas de navegación o planificación que terminaban apoyándose en el mismo motor.

**Inestabilidad de requisitos.**  
Algunas decisiones se concretaron después de desarrollar una parte del producto, como la forma de vincular exámenes a asignaturas o la diferencia entre disponibilidad recurrente y bloqueos puntuales. Por ello, el coste real podía cambiar una vez entendida mejor la funcionalidad.

### 4.4. Evolución de la precisión durante el proyecto

La mejora no fue uniforme, pero sí se pueden observar cambios en la forma de planificar:

1. **Sprint 1.** Las primeras historias se estimaron sin datos históricos ni experiencia con el stack. El trabajo se concentró principalmente en la definición del producto y del proceso.
2. **Sprint 2.** La integración de Flask, SQLite y JavaScript puso de manifiesto costes no previstos y hizo visible el efecto de la sobreambición. La retrospectiva llevó al equipo a reducir el alcance y mejorar la coordinación.
3. **Sprint 3.** Se terminó el arrastre del sprint anterior y se eligió menos trabajo funcional para incorporar pruebas y documentación. Este fue el primer ciclo en el que las pruebas se incluyeron como parte planificada del desarrollo.
4. **Sprint 4.** Se añadieron dependencias técnicas y se verificó que cerrar una historia podía requerir establecer primero otros módulos. La calendarización mostró especialmente la relación entre HU05 y HU07.
5. **Sprint 5.** El equipo tenía mayor familiaridad con las tecnologías y pudo desarrollar un volumen mayor de trabajo. La review muestra mayor número de incrementos terminados, aunque el resultado no permite demostrar una mejora cuantitativa del error de estimación.

Esta evolución muestra aprendizaje cualitativo: el equipo pasó de estimar una historia solo por su pantalla o su tabla de datos a considerar backend, frontend, persistencia, pruebas, integración y documentación.

### 4.5. Método que habríamos aplicado con la experiencia adquirida

Para un proyecto posterior, el equipo utilizaría el siguiente proceso:

| Elemento | Forma inicial | Forma propuesta |
|---|---|---|
| Unidad | Días sin equivalencia clara | Puntos de historia para complejidad relativa y horas-persona para desgloses técnicos |
| Historia | Estimación directa sobre una ficha amplia | Refinamiento INVEST y descomposición vertical antes de estimar |
| Escenario | Un único valor optimista | Valores optimista, probable y pesimista |
| Incertidumbre | Sin margen explícito | Buffer para integración, pruebas y riesgos |
| Datos | Sin histórico | Registro de estimación y esfuerzo real con la misma unidad |
| Calibración | Estimación fija al inicio | Reestimación progresiva y velocidad histórica de sprints anteriores |

Una estimación en tres puntos podría calcularse como:

$$VE = \frac{V_o + 4V_m + V_p}{6}$$

Por ejemplo, una historia con escenarios optimista de 4 horas-persona, probable de 8 y pesimista de 18 tendría un valor esperado de:

$$VE = \frac{4 + 4\cdot8 + 18}{6} = 9\ \text{horas-persona}$$

Este método no habría garantizado una estimación exacta, pero habría hecho visible la incertidumbre antes de comprometer la historia.

Además, las tareas técnicas deberían desglosarse por análisis, diseño, backend, frontend, persistencia, pruebas, integración y documentación. La estimación final tendría que acompañarse de capacidad disponible, dependencias y una revisión posterior en la retrospectiva.

### 4.6. Limitaciones de esta evaluación

No disponemos de los tiempos reales dedicados a cada HU, ni de una velocidad histórica registrada en puntos o horas antes del Sprint 2. Por ello:

- no podemos presentar porcentajes de desviación;
- no podemos asegurar que una HU estimada en más días consumiera proporcionalmente más horas que otra;
- no podemos atribuir todos los arrastres a la subestimación;
- sí podemos constatar el cambio de estrategia entre sprints y las decisiones que tomamos a partir de las reviews y retrospectivas.

La reflexión detallada y los datos por sprint también se conservan en [Reflexion-final-estimaciones-Sprints-1-a-5.md](Reflexion-final-estimaciones-Sprints-1-a-5.md).

[Volver al índice](#indice)

<a name="sec5"></a>

## 5. Código

Al probar el planificador nos interesaba comprobar tres cosas: cómo reparte las horas, qué datos guarda la aplicación y qué horario acaba viendo el usuario. Un fallo en cualquiera de las tres puede dejar un plan que a primera vista parece correcto. Por eso usamos pruebas distintas para cada parte.

### 5.1. Cómo elegimos los casos de prueba

Para el **reparto de horas** escogimos ejemplos cuyo resultado pudiéramos calcular a mano. En uno de ellos una asignatura necesita 600 minutos y solo hay una hora libre al día durante una semana. Al llamar al generador comprobamos dos cantidades con `unittest`: que asigna 420 minutos y que deja 180 pendientes. Si solo mirásemos que ha generado siete días, se nos podría pasar un error en la suma. [Pruebas del reparto](../../tests/test_reparto_horas.py)

Para las **rutas de Flask** usamos su cliente de pruebas y una base SQLite temporal. En HU04 probamos qué ocurre al crear y al editar una actividad con fecha de ayer, de hoy y de mañana. Elegimos las tres fechas porque el fallo puede estar justo en el límite: rechazar ayer está bien, pero rechazar hoy impediría apuntar una entrega para ese mismo día. También comprobamos qué pasa al actualizar una base antigua: la inicializamos dos veces y verificamos que conserva los datos. [Pruebas de la aplicación](../../tests/test_app.py)

Para la **interfaz** usamos Jest y jsdom. Podemos preparar las respuestas que recibiría el navegador y comprobar qué ocurre al interactuar con la página. Por ejemplo, si el alumno ya tiene un horario y falla la petición para generar otro, debe seguir viendo el anterior. Otro caso comprueba que al recargar la página recupera tanto el horario como los parámetros que eligió. La tabla de trazabilidad recoge las HU que revisamos y el nombre del test donde se puede comprobar cada caso. [Pruebas de la interfaz](../../tests/plan.test.js) · [Tabla de HU y pruebas](04-Codigo-y-pruebas.md#trazabilidad-entre-historias-y-pruebas)

### 5.2. Cómo usamos las pruebas durante el proyecto

Al añadir los descansos al calendario tuvimos que distinguir dos situaciones que se parecen en pantalla. Si hay dos sesiones seguidas, debe aparecer el descanso entre ellas. Si después de la primera sesión hay un bloqueo, mostrar ahí otro descanso daría una idea equivocada del horario. Dejamos un caso para cada situación. Más adelante, al incorporar el color automático de las asignaturas, ajustamos las pruebas de edición para comprobar también el valor del color que el formulario enviaba al servidor. [Descansos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f055f10) · [Edición de asignaturas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/4e996cb)

La revisión técnica también nos llevó a cambiar la forma de arrancar las pruebas. Como Flask puede inicializar la base de datos al importar la aplicación, la ruta de SQLite debe estar configurada **antes** de cargar los tests. El ejecutor crea una carpeta temporal, configura la ruta y comprueba que Flask está usando ese archivo. Así podemos repetir la suite sin tocar la base de desarrollo. [Corrección del aislamiento](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f45cf9d) · [Ejecutor de pruebas](../../tests/run_tests.py)

[Volver al índice](#indice)

<a name="resultados"></a>

### 5.3. Resultados y límites

Estas son las últimas ejecuciones registradas. Indicamos el commit en cada fila para que se pueda localizar el código exacto que se probó. [Registro de ejecuciones](../../tests/README.md#resultados-registrados)

| Commit | Python | Jest | Cobertura de sentencias de Python |
|---|---:|---:|---|
| `26baf82` | 216 superadas | 166 superadas en 10 suites | 1.341 de 1.427 sentencias ejecutadas, un 94 % redondeado |
| `de23032` | 217 superadas | 166 superadas en 10 suites | Sin medición publicada para esta revisión |
| `d135b94` (14 dic.) | 218 superadas | 168 superadas en 10 suites | Sin medición publicada para esta revisión |
| HU27 y HU41 (14 dic., sobre `f8ca3d1`) | 219 superadas | 171 superadas en 10 suites | Sin nueva medición |
| [`0c373bf` (15 dic.)](Contraste-RTF.md) | 219 superadas | 175 superadas en 10 suites | 1.342 de 1.428 sentencias ejecutadas (93,98 %) |

En el commit anterior a `d135b94` fallaba una prueba de Python. Habíamos quitado de Inicio el catálogo de módulos y la prueba seguía buscándolo, así que actualizamos la prueba.

La medición de `26baf82` incluye `app.py`, `planificador.py` y los módulos de `backend/`. El motor de planificación alcanzó el 97 %. En `backend/utils.py` quedaron 15 de 62 sentencias sin ejecutar (76 % de cobertura). El porcentaje cuenta las sentencias de Python ejecutadas durante las pruebas. La cobertura de ramas y la del código JavaScript quedan fuera de esa cifra.

Al revisar los tests encontramos un ejemplo de por qué conviene leer también las comprobaciones. En el reto de ajedrez hay un caso llamado «fallo de la API se muestra al usuario». Prepara una respuesta fallida y termina sin comprobar qué mensaje aparece. Aunque Jest lo cuenta entre los aprobados, queda pendiente verificar ese mensaje. Además, jsdom simula la página: para comprobar cómo se ve en un navegador real hace falta abrir la aplicación. [Prueba del reto de ajedrez](../../tests/daily-chess.test.js)

[Volver al índice](#indice)

<a name="repetir"></a>

### 5.4. Cómo repetir las pruebas

Desde la raíz del proyecto, con el entorno virtual de Python activado y Node.js 20 o posterior:

```sh
python -m pip install -r requirements-dev.txt
python -m coverage run --source=backend,app,planificador -m tests.run_tests
python -m coverage report -m
npm install --no-package-lock
npm run test:frontend
```

Para ejecutar solo el backend sin medir cobertura basta con `python tests/run_tests.py`. Cuando se etiquete la versión de entrega, los resultados de esa revisión se recogerán en la [verificación de la release](Verificacion-de-la-release.md).

### 5.5. Qué pasa con los datos al actualizar

Una instalación nueva empieza con las tablas vacías. Para probar una actualización preparamos una base antigua con un usuario, un To-Do ya marcado como completado y una asignatura de dificultad alta. Ejecutamos dos veces la inicialización, igual que si el alumno volviera a arrancar la aplicación después de actualizarla. El caso comprueba que la tarea sigue completada y que la asignatura conserva su dificultad.

Después se guarda un usuario nuevo con su propia tarea y asignatura y se comprueban sus fechas de creación. Así cubrimos los dos usos de la misma base: recuperar lo que el alumno ya tenía y seguir guardando datos tras la actualización. [Prueba de migración en SQLite](../../tests/test_app.py)

[Volver al índice](#indice)

<a name="sec6"></a>

## 6. Uso de IA Generativa

La IA generativa fue una herramienta esencial para sacar adelante el Planificador. Al empezar, sabíamos programar, pero teníamos poca experiencia conectando una página en JavaScript con Flask y una base de datos SQLite. La usamos para generar código y para que nos explicara el que íbamos a incorporar. Eso acortó mucho el tiempo entre elegir una historia en el sprint y tener una versión que pudiéramos ejecutar. Nuestro trabajo empezaba antes de pedir código, al acordar qué necesitaba el estudiante, y continuaba después, al integrarlo con los módulos de los compañeros, probar qué pasaba con los datos y decidir si la historia cumplía sus criterios de aceptación.

### 6.1. Aprender las tecnologías a partir del propio proyecto

Una de las primeras dificultades fue entender el recorrido de una acción de principio a fin. La lista de To-Dos es un buen ejemplo. Para el estudiante, crear una tarea consiste en escribir un título y pulsar un botón. Para nosotros, esa misma acción implicaba recoger el texto en JavaScript, enviarlo a una ruta de Flask, identificar al usuario de la sesión, guardar la tarea en SQLite y actualizar la lista con la respuesta del servidor. Entender cada fichero por separado ayudaba poco si seguíamos sin ver en qué momento pasábamos de uno a otro. [Implementación de las cuentas y la API de To-Dos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/677152c)

Ahí nos sirvió especialmente poder preguntar por nuestro propio código. Podíamos partir de una función concreta, pedir una explicación línea a línea y después ampliar la pregunta: quién llama a esa función, qué datos espera recibir y qué hace la pantalla si el servidor devuelve un error. Cuando la explicación daba por conocido algún concepto de Flask o de JavaScript, podíamos parar en ese punto y volver al ejemplo del Planificador. Esa posibilidad de repreguntar fue importante porque los miembros del grupo teníamos distinta experiencia con cada tecnología.

### 6.2. Generar código y avanzar más rápido

La usamos directamente para generar código. A partir de una historia de usuario, sus criterios de aceptación y los ficheros que ya teníamos, podíamos obtener una primera implementación sobre la que trabajar. Esto nos agilizó muchísimo la programación, especialmente en las primeras iteraciones. Antes de tener soltura con Flask, preparar desde cero una ruta, entender cómo recibir los datos del formulario y averiguar cómo devolver una respuesta que JavaScript pudiera utilizar nos llevaba bastante tiempo. Disponer de una primera versión nos permitía ejecutar antes la funcionalidad y dedicar más tiempo a ver qué ocurría al usarla.

A medida que creció la aplicación, aprendimos a dar más contexto. Por ejemplo, pedir que se tenga en cuenta la franja de concentración deja abierta una decisión importante: qué ocurre cuando un hueco libre empieza por la mañana y termina por la tarde. En nuestro motor, el tramo que coincide con la preferencia recibe prioridad y el horario resultante se muestra ordenado por hora. Este tipo de detalle explica por qué necesitábamos aportar los criterios de la historia y el comportamiento previo del planificador. Una propuesta puede ser correcta en Python y, aun así, repartir la semana de una forma distinta a la que hemos acordado como equipo. [Preferencias en el motor semanal](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f8981dc)

La mejora de ritmo que percibimos fue considerable, aunque no llevamos un registro de horas que permita darle un porcentaje. La notamos sobre todo en el tiempo que pasaba entre plantear una funcionalidad y tener algo que probar. También nos ahorraba interrupciones pequeñas pero frecuentes: recordar la sintaxis de una consulta, interpretar un mensaje de error o averiguar cómo se relacionaba un formulario con su ruta. La ventaja era mayor cuando podíamos señalar el fichero y explicar qué resultado esperábamos.

### 6.3. Entender, revisar y probar las propuestas

En la retrospectiva del Sprint 2 ya recogimos una dificultad real: nuestra falta de experiencia con estas herramientas hacía que a veces nos costara entender y controlar el código generado. Una respuesta extensa podía resolver la duda inicial y, al mismo tiempo, introducir varias decisiones que aún no sabíamos justificar. De ahí salió un criterio para los sprints siguientes: antes de integrar un cambio, necesitábamos poder explicar qué datos modifica, de qué parte de la aplicación depende y cómo comprobar que cumple la historia. [Historial de la retrospectiva del Sprint 2](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-2/_history)

En las pruebas también importaba formular bien la pregunta. Si se rechaza una clase por tener un horario inválido, comprobar el mensaje de error solo cubre lo que ve el estudiante. Al consultar después la lista de asignaturas se puede detectar si, pese al rechazo, se ha guardado una asignatura por accidente. Este caso del proyecto ilustra qué buscábamos al revisar una solución: entender el efecto completo de una operación y elegir una comprobación que pudiera descubrir el fallo. Las explicaciones de la IA nos ayudaban a razonar sobre el código; la evidencia de que el comportamiento era el esperado quedaba en la implementación y en la prueba correspondiente. [Corrección del horario y prueba de regresión](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/8ff8945)

### 6.4. Redactar y ordenar la documentación

Para redactar, primero concretábamos qué había que entregar. Si era una retrospectiva, aportábamos las dificultades que habíamos encontrado y los cambios que habíamos acordado para el sprint siguiente. Si era un acta de revisión, hacían falta los hallazgos, la respuesta del grupo revisado y los acuerdos. Le indicábamos a la IA qué información debía aparecer, qué estructura exigía la entrega y si convenía usar párrafos o una tabla. La IA nos ayudaba a convertir esas indicaciones en un borrador legible. Nosotros volvíamos al acta, a la wiki o a la issue cuando una frase dejaba dudas sobre quién había hecho un cambio o si estaba realmente terminado.

El formato dependía de para qué se iba a utilizar el documento. En una review interesaba distinguir qué incremento se podía enseñar y qué quedaba pendiente. En una retrospectiva, lo importante era explicar qué había pasado y qué íbamos a cambiar en el sprint siguiente. En el seguimiento de una revisión técnica, en cambio, resultaba más claro usar una tabla para relacionar el hallazgo, la acción acordada y su evidencia. Dar estas indicaciones antes de pedir la redacción nos ayudó a que los documentos quedaran más limpios y fueran más fáciles de consultar. [Reviews de los sprints](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/596e762) · [Retrospectivas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/1f6be7d)

Al reunir el material para la memoria final, la revisión más importante era comprobar que una mejora de redacción conservara el significado original. «Se propuso», «se implementó» y «se verificó» describen tres momentos distintos del proyecto. Si una historia seguía en revisión porque faltaba cumplir un criterio, tenía que seguir figurando así aunque el resto de la funcionalidad ya estuviera en la aplicación. Por eso las fechas, los estados y las atribuciones se contrastaban con la wiki, las issues, las actas o los commits correspondientes. La IA nos ahorró mucho trabajo al pasar de notas dispersas a un texto legible. Decidir qué podíamos afirmar en la entrega exigía volver a las evidencias del grupo.

Para preparar el apartado 7 también usamos ChatGPT para recopilar el trabajo de los cinco integrantes. Le pedimos que agrupara por persona y por sprint las aportaciones que aparecían en los commits, las issues, la wiki y las actas de las RTF. Así pudimos recoger tanto los cambios de código como el trabajo de documentación y las revisiones en las que participó cada uno. Cuando una tarea era compartida, volvíamos a la fuente para precisar qué parte podíamos atribuir a cada compañero.

[Volver al índice](#indice)

<a name="ejemplosia"></a>

### 6.5. Cómo trabajamos con la IA durante el proyecto

Al empezar sabíamos programar, pero teníamos poca práctica conectando JavaScript, Flask y SQLite en una misma aplicación. La IA tuvo un papel importante en la generación de código y pruebas: la usamos para producir primeras implementaciones de funciones y preparar casos de prueba, no solo para resolver dudas. Después adaptábamos las propuestas al proyecto y comprobábamos el resultado con los criterios de aceptación y las pruebas. También la usamos para entender código que había que modificar y preparar borradores de documentación. A veces nos ayudó más la segunda pregunta que la primera. Cuando ya teníamos algo delante, podíamos señalar qué comportamiento faltaba o qué decisión seguíamos sin entender.

También usábamos la IA para hacer una especie de RTF interna cuando queríamos saber qué nos faltaba. Por ejemplo, al revisar las historias de usuario le pedimos que señalara dependencias mal planteadas, historias duplicadas y criterios que todavía había que concretar. Con la memoria le pedimos que comparara lo que llevábamos escrito con las instrucciones de entrega. Así salió un detalle fácil de pasar por alto al leer un documento tan largo: el 2.6 tenía el título de Product Backlog, pero debajo empezaba directamente el 2.7. Con cada observación volvíamos a la ficha, a la wiki o al propio apartado para comprobarla y decidir qué corregir primero. Podíamos repetir esa revisión cada vez que la necesitábamos, también entre las RTF formales con los otros grupos.

#### Dos consultas para entender el proyecto

Los siguientes ejemplos recogen preguntas reales a ChatGPT y resumen las respuestas. En ambos casos la IA se usó para entender qué estábamos haciendo y cómo comprobarlo.

**Código · Validación de fechas en HU04**

- **Pregunta:** «Para lo de la fecha, ¿se ha usado una API?».
- **Respuesta resumida:** Sí, la API de nuestro propio backend Flask recibe y valida la fecha; no consulta un servicio externo. El navegador calcula la fecha mínima del formulario y Flask verifica por su cuenta qué día es en Madrid antes de guardar. La explicación nos permitió distinguir el aviso en pantalla de la validación del servidor. [Cambios y pruebas de HU04](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/1941511ff0b9cb07c886a289d7c347be8c604dce).

**Gestión · Evidencias de la memoria**

- **Pregunta:** «¿Qué es eso de reunir las evidencias en una memoria?».
- **Respuesta resumida:** No se trata de pegar todos los archivos. Para cada sprint conviene explicar qué se seleccionó, qué se pudo demostrar y qué pasó al siguiente, y enlazar dónde se comprueba. En el Sprint 2, por ejemplo, se completaron registro, acceso y To-Dos, mientras que las dos historias de asignaturas siguieron en progreso. [Sprint Backlog del Sprint 2](../sprint-backlogs/Sprint-2-Backlog.md) · [Versión de cierre](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/a61cbc3).

#### Joaquín Palmer Pifarré

Al probar la HU04 detecté que podía crear una tarea con fecha de ayer. Como Product Owner, concreté qué esperaba al usarla: debía poder poner hoy como fecha límite, pero la aplicación tenía que avisarme si elegía ayer. También pedí que se pudiera registrar un examen con su fecha. Para el desarrollo usé ChatGPT con el código de `main` y los criterios de aceptación de la historia, y le pedí que generara la implementación y las pruebas. La corrección enlazada recoge la validación en el formulario y en el servidor, además del caso de edición de una tarea antigua. [Incidencia de fechas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/48) · [Cambio y pruebas de HU04](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/1941511ff0b9cb07c886a289d7c347be8c604dce)

También recurrí a ChatGPT para entender qué había que observar al probar un cambio. Un caso que me quedó claro fue el alta de una clase con horas inválidas. Yo podía ver el mensaje de error y pensar que todo había ido bien. Al volver a consultar las asignaturas aparecía la pregunta importante: ¿se había creado una asignatura a pesar de rechazar la clase? Incluí esa segunda comprobación en la prueba. [Corrección del horario y comprobación de los datos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/8ff8945)

En la RTF de UniMovil fui jefe de revisión y registrador. ChatGPT me ayudó con la revisión del código y a redactar algunas observaciones del informe. Al revisar el borrador vi que la parte técnica tenía demasiado peso, así que pedí que se diera prioridad a la documentación de gestión. También fijé el alcance en los sprints 1 a 9 porque el 10 seguía abierto. En la reunión repasamos los hallazgos con el grupo de UniMovil y dejé constancia de los acuerdos en el acta. [RTF documental de UniMovil, apartado 3.2](#rtf-documental-de-unimovil)

#### Antonio Bucciarelli Imbrondone

Durante el desarrollo del proyecto utilicé principalmente ChatGPT y Gemini. Al principio recurrí a estas herramientas sobre todo para el desarrollo del código, ya que tenía conocimientos de programación, pero poca experiencia trabajando con una aplicación web en la que tuviese que conectar el frontend con un servidor Flask y una base de datos SQLite.

Uno de los primeros problemas que tuve que resolver fue la incorporación del registro y el inicio de sesión de los usuarios. Hasta ese momento, la aplicación disponía de una lista de To-Dos, pero al introducir las cuentas necesitábamos que cada usuario tuviera acceso únicamente a sus propias tareas. Utilicé la IA para ayudarme a entender cómo gestionar las sesiones en Flask, cómo relacionar las tareas con el identificador de cada usuario y cómo modificar las peticiones que se realizaban desde JavaScript. A partir de esas propuestas fui adaptando el código a la estructura que ya teníamos en el proyecto.

Una de las cosas que aprendí durante este proceso fue la importancia de comprobar qué ocurría cuando intervenían varios usuarios. Podía registrarme, iniciar sesión y crear una tarea correctamente, pero eso todavía no demostraba que otra cuenta no pudiera acceder a ella. Para comprobarlo incorporé pruebas que simulaban dos usuarios distintos y verificaban que cada uno pudiera consultar y modificar únicamente sus propios To-Dos.

[Implementación de la autenticación](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/677152c) · [Integración y pruebas de HU20, HU21 y HU27](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/ec77360)

Más adelante también utilicé la IA como apoyo para desarrollar las historias relacionadas con la dificultad y la prioridad de las asignaturas (HU12) y las preferencias de estudio (HU16). En esta última surgían situaciones que no eran tan evidentes cuando redactamos la historia. Por ejemplo, si un estudiante indicaba que prefería estudiar por la tarde y tenía libre de 13:00 a 16:00, necesitábamos decidir cómo aprovechar ese intervalo sin perder la hora disponible antes de las 14:00. Este tipo de situaciones me sirvió para concretar mejor lo que esperaba del algoritmo y plantear pruebas que permitieran comprobar su comportamiento.

[Desarrollo de HU12](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/ae5c930) · [Priorización de franjas de concentración](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f8981dc)

Durante las últimas semanas del proyecto, el uso que hice de la IA cambió bastante. Empecé a utilizar ChatGPT con acceso al repositorio de GitHub para revisar la documentación, contrastar las historias de usuario con el código desarrollado y localizar contradicciones entre las issues, el Product Backlog y la memoria final.

Un ejemplo fue la revisión de las historias relacionadas con los To-Dos. Al analizar HU27, HU28 y HU29 vimos que el filtrado por estado y la búsqueda por título podían recogerse como criterios de aceptación de la misma funcionalidad. Posteriormente, al revisar la implementación, también detectamos que todavía quedaba por completar la búsqueda por título, por lo que fue necesario modificar el código y añadir sus correspondientes pruebas antes de considerar terminada la funcionalidad.

[Consolidación de las historias](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f7ab848) · [Implementación de la búsqueda y sus pruebas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/dbb464c)

Por último, utilicé ChatGPT para revisar las observaciones recibidas en las revisiones técnicas formales y comparar la documentación que habíamos elaborado con las instrucciones de la entrega final. En varias ocasiones tuve que pedirle que volviera a comprobar sus propuestas porque algunas conclusiones no coincidían con el estado real del repositorio. Esto me hizo darme cuenta de que, cuanto más contexto proporcionaba y más concretas eran las instrucciones, más útiles resultaban las respuestas. También aprendí que una propuesta podía estar bien redactada y, aun así, describir incorrectamente lo que habíamos desarrollado.

[Revisión de los requisitos y las RTF](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/361c757) · [Actualización del análisis INVEST](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/605d320)

#### Yong Sheng Zhou Zhou

Utilicé Copilot, Gemini y Claude para preparar primeras versiones de código, entender funciones y depurar errores. Cuando una operación pasaba por varios ficheros, les daba el fragmento y les pedía que siguieran el dato desde la pantalla hasta SQLite. Después repasaba la función con esa explicación delante. Si un comentario decía que ya se había validado un dato, buscaba la condición concreta que lo comprobaba antes de dejar el comentario en el código.

En la gestión del temario tuve que decidir algo que parece pequeño hasta que se usa la aplicación. En el título de un tema podía quitar los espacios que sobraban, pero en unos apuntes de varias líneas quería conservar los saltos que había escrito el estudiante. Preparé una prueba que guardaba y recuperaba ese texto. Para el borrado de asignaturas comprobé otra situación: si la operación fallaba a medias, tanto la asignatura como sus actividades debían seguir como estaban. Pedir a la IA posibles causas o una primera prueba me ayudaba a empezar. Para dar el cambio por bueno tuve que precisar qué datos debían quedar después y comprobarlo en la base de pruebas. [Borrado de asignaturas y conservación de los datos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/646749ac7d739d33050eae15139cef1d042be4d5)

En el equipo también repartimos el trabajo de revisión. Antonio distinguió qué datos eran imprescindibles para generar el plan y qué preferencias solo cambiaban el resultado cuando estaban configuradas. Andrés preparó el registro donde seguimos los hallazgos de las RTF y Pablo separó las rutas y el acceso a datos cuando revisamos el tamaño de `app.py`. Recogemos sus aportaciones por sprint en el apartado 7. [Revisión de HU06](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/6df929aee5efab8059d3c97ec7aa38ef9dc6b5d9) · [Reorganización del backend](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/6b0a96d73e3100d83e1570ee97f3a22d477a63c8)

#### Andrés Fernández Cordero

He usado Claude durante todo el proyecto. En la parte final trabajé con Claude Code, que puede leer el repositorio, ejecutar las pruebas y modificar archivos. Con él preparé el seguimiento de las RTF, varias correcciones de código y buena parte de los textos que figuran a mi nombre en esta memoria. La forma de trabajar era ir por partes: le pedía un apartado, me enseñaba lo que había cambiado o me lo resumía, y yo decidía si se subía o había que corregirlo.

Mis peticiones solían ser cortas. «Empieza por 2.1», «¿en qué consiste el 2.3?» o «vuelve a mirar lo que hay y dime lo que queda por hacer» bastaban porque podía consultar el repositorio y las instrucciones de la entrega. Cuando la petición era demasiado abierta, el resultado no siempre era el que esperaba. Al pasar los documentos a la memoria borró los archivos originales, y tuve que aclararle: «Prefiero no borrar nada, simplemente actualizar Memoria Final». Los recuperamos antes de subir el cambio.

También hubo que corregir cosas que sonaban bien y no estaban respaldadas. Un borrador del 2.1 explicaba por qué habíamos elegido Flask con motivos que no aparecían en ningún documento, y los quitamos. Desde entonces los textos se contrastan con los commits, las issues y la wiki. Así salió, por ejemplo, que mi ficha del apartado 7 enlazaba la HU19 a un commit que solo contenía una copia del proyecto subida por error.

En las pruebas me sirvió para localizar fallos. El 14 de diciembre, al ejecutar las dos baterías, una prueba de Python falló porque buscaba en Inicio un bloque que ya habíamos retirado. Antes de tocar nada comprobamos si el error estaba en la aplicación o en la prueba. Era la prueba, y bastó con cambiar una línea. [Corrección de la prueba](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/d135b94c8301b6191402a704e6689343c9ae59f5) · [Registro de seguimiento de las RTF](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/3969350bc651696a11c47c629e56d39fd765da96)

#### Pablo Hernández Roldán

Durante el desarrollo del proyecto utilicé Google Antigravity para generar y comentar el código, y ChatGPT y Gemini para que me ayudaran a entenderlo. A la hora de trabajar con Antigravity solía empezar redactando un prompt largo y detallado en el que especificaba el contexto de la funcionalidad, los objetivos, las tareas concretas y los archivos que había que tocar. Al abordar tareas que cruzaban varias capas de la aplicación —como el horario de clases (`HU05`) y los periodos no lectivos, donde era necesario añadir tablas en SQLite, endpoints en Flask, la cuadrícula en `static/horario.js`, estilos y pruebas—, darle ese marco completo evitaba propuestas desconectadas del resto del proyecto. Cuando la IA terminaba la primera versión, le pedía iterar sobre lo que había hecho para pulir el resultado y, después, que dejara el código comentado. [Horario de clases y festivos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/bf8af39a954acca71c25ebf6f1a7f66e44785265)

Para revisar cambios extensos sin perderme en los detalles desde el principio, seguía un orden de arriba abajo. Primero miraba únicamente la estructura general de las funciones para saber qué hacía cada una y cómo se repartían el trabajo, sin preocuparme todavía por cómo estaban implementadas por dentro. Una vez tenía ese mapa claro, pedía ayuda a ChatGPT o a Gemini para entender la lógica interna. Cuando había demasiadas funciones o algunas eran muy largas —como ocurría en `static/horario.js` o en la lógica de disponibilidad—, me centraba en las más importantes, como `obtener_intervalos_ocupados` e `is_time_slot_available` o las validaciones de solapamiento. Además, en varias ocasiones pedí explícitamente a la IA que comentara fragmentos de código que no entendía para facilitar su lectura, algo que también apliqué de forma general sobre `app.py`, `planificador.py` y los ficheros de `static/` para hacerlos más comprensibles para todo el equipo. Solo cuando la implementación me quedaba clara pasaba a probar las nuevas funciones y sus pruebas (`tests/test_horarios.py` o `tests/test_app.py`) y, si todo iba bien, hacía commit; si aparecía algún error, le explicaba a Antigravity qué fallaba y por qué, y repetía el ciclo. [Comentado de funciones](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/b0e15c8a4037ad27b7af41b9b460ea42d87cf24f)

Uno de los cambios más importantes que implementé con ayuda de la IA fue la reestructuración del backend para resolver los hallazgos `G4-M-05` y `G5-25` de las revisiones técnicas formales. Hasta el Sprint Final, prácticamente toda la lógica del servidor y las rutas de Flask se habían ido acumulando en un único archivo `app.py` de más de 2.300 líneas: ahí convivían la inicialización y migraciones de SQLite, la autenticación, los To-Dos, las asignaturas, los horarios, las tareas, la planificación semanal, los recordatorios y los minijuegos. Ese tamaño dificultaba localizar dónde se resolvía cada petición, hacía costoso cualquier cambio aislado y aumentaba el riesgo de introducir efectos colaterales en otras funcionalidades, además de volver mucho más complejo entender el servidor cuando todavía estábamos aprendiendo Flask. Apoyándome en Antigravity para reorganizar el código y en ChatGPT y Gemini para revisar cómo encajaban las piezas, dividí `app.py` en el paquete `backend/`: separé el acceso a datos y las migraciones en `backend/db.py`, las utilidades comunes en `backend/utils.py` y cada dominio en un Blueprint independiente (`auth.py`, `todos.py`, `asignaturas.py`, `horarios.py`, `tareas.py`, `planificacion.py`, `recordatorios.py` y `juegos.py`). De ese modo, `app.py` quedó reducido a menos de cien líneas como punto de entrada que registra los blueprints y reexporta los símbolos compartidos, lo que mejoró notablemente la claridad y el entendimiento del código. En la misma intervención retiré una consulta obsoleta que seguía en recordatorios y adapté las pruebas en `tests/test_app.py` y `tests/test_configuracion_recordatorios.py`. [Resolución de M-05 y modularización del backend](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/6b0a96d73e3100d83e1570ee97f3a22d477a63c8) · [Seguimiento de las RTF](../rtf/Seguimiento.md)

En el ámbito de la documentación también utilicé la IA como apoyo para mejorar la redacción y sintetizar cambios e información que estaban repartidos por diferentes partes del proyecto. Me ayudó, por ejemplo, a mantener actualizados los documentos de [base de datos](../tecnica/03-Base-de-datos.md) y [API](../tecnica/04-API.md) tras incorporar nuevas tablas y rutas, y más adelante a reunir y estructurar mis aportaciones por sprint en el [apartado 7.5](#ficha5) a partir de los commits, las pruebas y el historial del repositorio.

A modo de reflexión final, muy frecuentemente no entendía en profundidad el código utilizado, ya que empleaba conceptos, decoradores, patrones de Flask o consultas que no habíamos dado en clase. Aun así, gracias a las explicaciones que iba pidiendo a ChatGPT y Gemini y a los comentarios añadidos en los ficheros, logré al menos hacerme una idea general de lo que hacía la IA en cada módulo. Ha sido una herramienta muy útil para sacar adelante funcionalidades completas y mejoras de arquitectura como la modularización del backend, pero me ha faltado sentirme más en control del desarrollo: a menudo no sabía exactamente qué estaba haciendo el código por debajo y tenía que confiar en la IA y en sus propias explicaciones para seguir avanzando.

[Volver al índice](#indice)

<a name="sec7"></a>

## 7. Descripción del trabajo realizado por cada miembro del grupo

La distribución de commits muestra la actividad registrada bajo cada cuenta de GitHub. Para valorar las aportaciones individuales también hemos tenido en cuenta el análisis, la coordinación, la documentación, las pruebas, las revisiones, las reuniones y la integración de cambios. Las cinco fichas siguientes relacionan estas tareas con las evidencias disponibles.

[Volver al índice](#indice)

<a name="ficha1"></a>

### 7.1. Joaquín Palmer Pifarré — Product Owner y desarrollo

Mi trabajo empezó con la organización del proyecto y la definición de las primeras historias de usuario, y continuó con el desarrollo de la aplicación, las pruebas y la documentación de la entrega. Mis aportaciones principales de código fueron la primera lista de To-Dos, la gestión de tareas, entregas y exámenes y el motor de planificación semanal. También trabajé en la interfaz, el calendario, los recordatorios, la personalización del perfil y los juegos. En las partes compartidas distingo mi cambio concreto del trabajo que ya habían hecho otros compañeros.

**En esta ficha:** [Trabajo por sprints](#joaquin-71-sprints) · [Revisiones técnicas](#joaquin-71-rtf) · [Sprint Final y memoria](#joaquin-71-entrega) · [Pruebas y regresiones](#joaquin-71-pruebas) · [Balance](#joaquin-71-balance)

<a name="joaquin-71-sprints"></a>

#### Sprint 1 · Arranque del repositorio, historias y tablero (18 de septiembre–2 de octubre)

- **Arranque en GitHub.** Hice el [primer commit del repositorio](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/cdd8c8089100081990a9606480579e6f86c7778b) y preparé el [README inicial](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/b5a114517405a1f95b0255647a8b95b56df472f3). Dejé por escrito la finalidad del Planificador, el alcance que manejábamos al empezar y cómo se organizaría el trabajo. Actualicé el listado de integrantes y añadí la [licencia del repositorio](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/6b052b8f9547457d994052e04758e4712bbcd0a3).

- **Creación del Product Backlog en GitHub Issues.** El 30 de septiembre publiqué las primeras 20 issues. Pasé al tablero historias que antes era fácil confundir como una sola funcionalidad: gestionar [asignaturas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/1), indicar [disponibilidad](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/2), registrar [actividades con plazo](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/4), introducir el [horario de clases](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/5), [generar el plan](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/6) y [mostrarlo en el calendario](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/7). También quedaron recogidas las ideas de edición manual, descansos, seguimiento, recordatorios y registro. En las fichas detallé lo que quería poder hacer el estudiante, por qué aportaba valor, la estimación inicial y qué se tenía que comprobar para dar cada historia por hecha. Seguí usando ese sistema durante el proyecto: a fecha de 12 de diciembre, el historial recoge 51 issues abiertas desde mi cuenta, entre historias, propuestas de mejora y fallos detectados.

- **Montaje del tablero.** Monté el tablero de GitHub Projects para que el backlog no quedara como una lista de texto. Organicé el recorrido de las tarjetas por `To Do`, `In Progress`, `In Review` y `Completed`. Las tarjetas enlazaban con sus issues, de modo que se podía ver el estado de una tarea y abrir la ficha con sus criterios. El [flujo publicado en el README](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/642bd5cf5000fe5277d97b26c6476045ccbaffbc/README.md#metodolog%C3%ADa) explica cómo separábamos el Product Backlog del trabajo seleccionado para cada sprint.

- **Documentación de la propuesta inicial.** En el [README del 1 de octubre](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/b5a114517405a1f95b0255647a8b95b56df472f3) organicé por separado los objetivos del producto, las funcionalidades previstas, la primera propuesta técnica y el flujo de Scrum. Quedaron enlazadas las primeras 20 historias del Product Backlog. Marqué la instalación y la estructura del código como partes todavía por completar: ese documento describía el alcance de partida, no una aplicación que ya pudiera ejecutarse.

Mi parte en este sprint se centró en el arranque y la organización. La lista de To-Dos como funcionalidad se programó en el siguiente sprint.

#### Sprint 2 · Primera lista de To-Dos y paso a Flask (2–20 de octubre)

- **Historias del primer incremento.** Abrí la [HU27 de To-Dos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/29) y me asigné la tarea. Abrí también la [HU21 de inicio de sesión](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/22), distintas historias sobre estadísticas y seguimiento y las fichas del [apartado individual de asignatura](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/24) y del [temario](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/27). Dejé separados el registro, el inicio de sesión y la gestión de las notas rápidas para que se pudieran comprobar por separado.

- **Backend de la primera versión de To-Dos.** Implementé la [aplicación Flask con SQLite](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/081e2819b08dc217055f6820dc19d4fa56f4258d) y la tabla que guardaba el título y el estado de cada nota. Añadí operaciones para listar, crear, editar el título, marcar o desmarcar una nota y borrarla. Validé que el título no estuviera vacío, limité su longitud y devolví mensajes distintos si la tarea no existía o los datos no eran válidos. El estado guardado en SQLite se devolvía a la interfaz como un booleano.

- **Interfaz y puesta en marcha.** Preparé la [plantilla HTML](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c8502673e8b8f69f5843e9e0d115633fc492f90f), la [hoja de estilos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c1d10d9d4b8859910c777173861c04394d5eef9d) y el [JavaScript conectado a la API](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/961f8d5ce61028c9f9fe4ba19390f2cc0cc80473). La interfaz distinguía pendientes de completadas y permitía hacer las operaciones desde la propia lista. Añadí las dependencias y dejé una [guía de instalación y del funcionamiento de la lista](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/ae84099dc3a723754f06e2d6bceb1bef03ec16b6). Esa fue mi implementación inicial; Antonio integró los To-Dos con el registro y el inicio de sesión en la [versión conjunta del incremento](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/ec773607fc67b49f1b234e9fadfc393b71b72c44).

- **Decisión tecnológica documentada.** Actualicé el documento en el que discutíamos las alternativas para la arquitectura. Dejé reflejada la elección de [Python con Flask, SQLite y HTML, CSS y JavaScript](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/775518114d6b18ef60b64205b3079909cae95e93) y su relación con el diseño inicial del registro, el inicio de sesión y la lista. Las alternativas anteriores quedaron como opciones que valoramos, no como tecnologías utilizadas en el producto entregado.

- **Guía de la primera lista de To-Dos.** Enlacé la HU27 con un documento en el que expliqué cómo ejecutar el prototipo, dónde se creaba `todos.db`, qué enviaba la interfaz en JSON y qué rutas servían para listar, crear, modificar o eliminar notas. También dejé escritas las limitaciones de esa versión: no había cuentas ni aislamiento y todavía estaba pendiente la aceptación del incremento. Eso permite distinguir mi prototipo de la integración con autenticación que hizo Antonio. [Guía de implementación inicial](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/ae84099dc3a723754f06e2d6bceb1bef03ec16b6)

- **Primeras páginas de la wiki.** El 18 de octubre, ya en el Sprint 2, abrí la [portada de la wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Home/a5fa321cce89c8dfba1c876740d4a2607724bdd2) e incorporé la [página inicial de tecnologías y diseño](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-1%3A/4f2ef045a8c4b55a5cd11c684e96f4ed74fafebd). Preparé una tabla con la función de Flask, SQLite y cada tecnología del navegador. También anoté cómo se comunicarían JavaScript y Python mediante peticiones HTTP con JSON y qué diseños quedaban por revisar. Aunque la página se titulaba «Sprint 1», la documentación se incorporó el 18 de octubre.

#### Sprint 3 · Pruebas iniciales de backend y seguimiento de los To-Dos (20 de octubre–3 de noviembre)

- **Batería inicial de pruebas.** Añadí una [suite provisional con unittest](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/446fc2530fb0d7d617f5acf9caf6533b9e15b115) usando el cliente de prueba de Flask y bases de datos SQLite temporales. Preparé casos de registro, inicio de sesión y operaciones de To-Dos, tanto para el funcionamiento esperado como para entradas no válidas y la separación de datos entre cuentas. Dejé por escrito [cómo ejecutar esa batería y sus limitaciones](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/3a440aa63cb2274dbf4898336d1abbac8ee6e684). Formó parte del trabajo inicial de pruebas del equipo; la organización y el aislamiento de la batería se mejoraron después.

- **Incidencias separadas y comprobables.** Abrí cuatro issues a partir de las comprobaciones del backend: dos sobre la separación de datos al editar o eliminar To-Dos y otras dos sobre [la respuesta cuando una nota no existe](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/34) y [la validación del estado completado](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/35). Mi aportación en esas cuatro fue identificar y documentar los casos. Las comprobaciones y cierres posteriores no los doy por realizados por mí.

- **Complemento a planning, review y retrospectiva.** Incorporé una [revisión a la wiki del Sprint 3](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-3/85617a4519e94c4bd030cbd98833f67ddfa2b658) y un [documento de apoyo](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c3c8539d0d3ea66959605bcd1ab5358c60b8687f) con el alcance, el seguimiento y propuestas para la review y la retrospectiva. Especifiqué dos mejoras para la lista: [HU28, filtro por estado](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/36), y [HU29, búsqueda por título](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/37). Diferencié esas propuestas de lo que ya estaba implementado. El filtro sí acabó incorporado, pero la búsqueda por título quedó pendiente.

- **Qué se podía demostrar y qué seguía sin verificar.** En el [registro del 2 de noviembre](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c3c8539d0d3ea66959605bcd1ab5358c60b8687f) puse en una tabla la lista inicial de To-Dos, las cuatro incidencias del backend y las propuestas de filtro y búsqueda. Para cada propuesta anoté condiciones concretas: lista vacía, separación de cuentas y filtros que no alteran las notas guardadas; para la búsqueda, coincidencia parcial sin distinguir mayúsculas. Dejé constancia de que la batería provisional tenía cuatro casos marcados como fallos esperados y que faltaba verificar su ejecución. El documento era complementario: dejé sin rellenar la fecha y los acuerdos de las reuniones que no podía acreditar. [Versión publicada en la wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-3/85617a4519e94c4bd030cbd98833f67ddfa2b658)

#### Sprint 4 · Tareas, entregas y exámenes (3–17 de noviembre)

- **Gestión de actividades con plazo.** Implementé la [HU04](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/88cfeb501bb4508ed7983f37d37bfdebcb66f300) como un módulo distinto de los To-Dos. Una nota rápida puede marcarse y borrarse sin más. Una actividad del planificador tiene tipo, fecha límite y tiempo estimado, y se puede usar al generar el plan. Añadí el guardado en SQLite, las operaciones de alta, consulta, edición y borrado en Flask y el formulario y listado en la interfaz. Escribí casos para comprobar validaciones, persistencia y el alcance de cada cuenta.

- **Fechas, tipo examen y compatibilidad con bases existentes.** Abrí la [incidencia sobre fechas pasadas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/48) y la corregí tanto en el servidor como en el formulario. Permití elegir el día actual y conservé la posibilidad de consultar una actividad antigua sin obligar a cambiar su fecha si solo se editaba otro campo. Incorporé el tipo «examen» y su fecha. Para las instalaciones anteriores adapté la tabla de actividades sin perder los registros ni reasignar sus identificadores. Añadí las [pruebas de fechas, nuevo tipo y migración](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/1941511ff0b9cb07c886a289d7c347be8c604dce) en el mismo cambio.

- **Análisis de historias.** Elaboré un [análisis INVEST de las 29 historias que manejábamos entonces](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/71733165828405c6344c9190e552c1803dcf563f), revisando qué dependencias tenía cada una, qué valor aportaba y cómo comprobarla. Abrí las fichas de accesibilidad y otras propuestas, como exportación del horario, deshacer un borrado o confirmar cambios; quedaron como trabajo de backlog, no como funciones entregadas.

- **Documentación técnica.** Preparé e indexé la [documentación técnica inicial](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/7f1d5f5d36973c36c992b4c43b4a0fd316c55dfb): requisitos y alcance, recorrido de los datos entre navegador y servidor, tablas de SQLite, operaciones de la API de Flask y manual de arranque. Sirvió como referencia para las siguientes ampliaciones, que afectaban a varias capas a la vez.

- **Documentos técnicos del 6 de noviembre.** En [requisitos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/a24a55c1a714da5673c4d89ca9acdb210dbe9770) separé lo que ya se podía usar de lo que seguía en el backlog. En [arquitectura](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/e44a37389616ff4af27383a60fd814e5f7fea43e) dibujé el recorrido navegador → Flask → SQLite y expliqué qué responsabilidad tenía cada carpeta. En el [modelo de datos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/94f24eed32865cc45704251731d109343d4d74f3) documenté las tablas de aquella versión y qué columnas se añadían al abrir una base antigua.

- **Contrato de la API y guía para reproducir el arranque.** En la [guía de la API](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/ba9a69a477ba3719c652a12ed5e728c20fd58a3e) describí qué campos se mandaban, qué códigos esperar y por qué las rutas privadas toman el propietario de la sesión, no de un dato enviado por el navegador. El [manual](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/4ebd25ead60c6d61f310dfda812c8eeab17f64f4) distinguía instalar lo necesario para abrir la app de instalar Node para ejecutar Jest. Incluyó problemas comunes, como el puerto ocupado o ejecutar la aplicación desde otra copia del proyecto. Reuní los cinco documentos en un [índice técnico](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/7bca8b93fe452029cf7ee5e896859949d96a070a).

- **Refinamiento por historia en INVEST.** Además de aplicar los seis criterios, dejé observaciones que se podían convertir en comprobaciones: validar nombres vacíos o duplicados en HU01, distinguir las franjas solapadas en HU02 y fijar qué debía ocurrir si no cabían todas las horas en HU06. También señalé que las horas de inicio y fin podían quedar como criterio de HU07 en vez de contar como otra funcionalidad. El [análisis original](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/7173316) era una revisión de las fichas, no una confirmación de que esas funciones ya hubieran pasado sus pruebas.

#### Sprint 5 · Motor semanal, interfaz y funcionalidades complementarias (17 de noviembre–1 de diciembre)

##### Backlog, review y seguimiento

**Refinamiento del Product Backlog.** El 23 de noviembre redacté la HU55 para una posible clasificación privada de horas de estudio entre amigos. Había que resolver qué entendíamos por «horas estudiadas»: alguien puede tener dos horas en su calendario y haber estudiado solo una. Por eso dejé como criterio contar los minutos efectivos de sesiones terminadas, descontando las pausas.

También concreté quién podría ver los datos y qué debía suceder si alguien retiraba su consentimiento. Vinculé la ficha con su issue y la dejé pendiente de desarrollo. Así el equipo podía valorar la propuesta en un planning posterior sin incluirla entre las funciones entregadas ese sprint. [Ficha y criterios de HU55](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/0683113b4a3fde46f33ca5819edd79a70634cebc) · [Issue 55](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/55)

**Preparación de la Sprint Review.** El 21 de noviembre preparé un registro para que el equipo pudiera revisar los cambios por historia. Por ejemplo, el fallo al editar una asignatura pertenecía a HU01: anoté la corrección en su ficha y evité contarla como una historia nueva. En HU04 sí había cambiado un criterio del producto: un examen tenía que estar asociado a una asignatura y tomar de ella las horas de preparación.

Para ambos casos indiqué qué pruebas se habían añadido y qué comprobación seguía pendiente. En ese momento aún faltaba confirmar su ejecución. Dejarlo escrito permitía llegar a la review sabiendo qué se podía demostrar y qué había que verificar antes de darlo por terminado. [Registro de cambios y verificaciones pendientes](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/80d291919aa2ba4ace0e093db2705398b129dada)

**Seguimiento del código y las historias.** Registré los cambios de planificación, avisos, personalización y ajedrez en el [seguimiento del Sprint 5](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/be3859b08797a90652eb069ab2cd6e6b80568885). Abrí las fichas del [modo claro y oscuro](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/50), el [ancho del panel](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/51) y el [ajedrez diario](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/54). La [HU42](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/52) se marcó como duplicada porque el motor y la vista de calendario ya quedaban representados por las historias existentes. No conté ese cierre como una funcionalidad adicional.

**Evidencia de incorporación frente a verificación.** En la [actualización del 22 de noviembre](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/0e5e3df96e8b2bb385177b085d56f6f3123e0163) registré qué historias se habían marcado como completadas por estar en el código (calendario, modo oscuro y ajedrez). Dejé por escrito que ese estado no certificaba las pruebas ni la revisión manual. Para HU06, HU13 y HU41 mantuve anotadas las comprobaciones que faltaban en ese momento.

##### Horario, motor semanal y calendario

**Horario de clases y calendario de estudio.** Son dos vistas relacionadas. El horario que Pablo (HeliosRH) había implementado guardaba las [clases y los periodos no lectivos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/bf8af39a954acca71c25ebf6f1a7f66e44785265). Sobre esa vista ajusté el ancho de las columnas, el espacio de las franjas y la forma de mostrar los bloques. Corregí el recorte de los nombres en clases cortas, dejé visibles las horas, ajusté la presentación del aula y añadí el [nombre completo al pasar sobre el bloque](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/6bb7f8e06317237302e8fa462a8989fbfb30dc5a). Después hice que el generador usara los datos de ese horario para reservar las horas ya ocupadas.

**Motor de generación semanal (HU06).** Implementé el [motor inicial en planificador.py](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/61843cdb70c03c60ba9c89199f34bc55ab648fc6) y lo [conecté a Flask y a los datos del usuario](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/d51ae05021423a578e1237c0eca824fbae8bd78b): asignaturas, actividades, horario de clases y periodos libres. El motor calcula una ventana de siete días, descarta los tramos ocupados y monta sesiones dentro de las horas disponibles.

Añadí parámetros para la duración de sesión y de los descansos, comprobaciones de entradas y pruebas para evitar solapamientos y para no mezclar los datos de distintas cuentas. Este fue el núcleo que después ampliamos; por ejemplo, Antonio añadió la [preferencia por franja de concentración](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f8981dc929d481a325e89547035162e18dbaa673) sobre el generador.

**Reparto de horas y exámenes.** Incorporé los objetivos semanales editables de asignaturas y actividades al guardado, los formularios y el reparto. Cambié el cálculo para que primero intente cubrir las horas objetivo y después use los huecos restantes según prioridad y dificultad. Ajusté el tamaño de los últimos bloques para poder alcanzar objetivos expresados en minutos, sin redondearlos siempre a sesiones completas.

Las tareas sin asignatura se conservan como actividades independientes. Vinculé los exámenes a su asignatura: tienen fecha, pero las horas de preparación salen del objetivo semanal de la materia y no se suman por duplicado. Añadí un aviso al usuario si no cabe todo el tiempo solicitado. Véanse el [reparto en dos fases](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/40fdb89e91dfe03b40a274bc39af0ec739bd0bed), la [vinculación de exámenes](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/58befb9917d81ae255c7128391ecee5c5ca266b4) y las [pruebas de reparto y asociación](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/b43c5066a9a0e4df4688b4713e2554cde2e1fcf3).

**Visualización, bloqueos y recuperación del plan (HU07).** Añadí los [controles y la vista de calendario de estudio](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c2130e2142cbb736a13ea47d0e2ef5a9c1ded7d1) y el [renderizado de sesiones por día](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/2dc2443f52a99209bad78c4f29411ec8464a2a0d). Implementé una cuadrícula de siete días para indicar compromisos concretos antes de generar, guardar su motivo, editarlos o borrarlos. Conecté los bloqueos con la API y el motor para que el horario generado los respetara y mostrara su motivo. Son bloqueos por fecha, no una disponibilidad que se repita cada semana.

Guardé además el [último plan por cuenta en el navegador](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/de00c30e2516b823599bd80b9fb5ded51f079568), lo recuperé al recargar y añadí comprobaciones para descartar planes incompletos sin perder el anterior si falla una regeneración. Incorporé un [resumen en Inicio](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/2c1645814e9b77443cdd6b1b47b315862946fc07) y lo sincronicé con el calendario. Probé la selección de franjas, el guardado, la recuperación y el estado vacío. Véanse los [bloqueos en el motor](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/8dcc6256befe3ed277646703caac0bd23b7b77da) y las [pruebas de la cuadrícula](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f0b79589eea0f754d4c8341779cbf7c7068ecff4).

##### Recordatorios, navegación y personalización

**Recordatorios ligados a la agenda (HU19).** Sobre la [base de recordatorios desarrollada por Andrés](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/624916da7acaaa8ceb573291e6589ab972d0a51a), hice configurable la antelación con que se muestran los avisos de actividades próximas. Añadí el [guardado en SQLite por usuario](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/a52e55828800f21d4ba59188232b2aea754975fb) y conecté esa preferencia con el filtro del listado. Preparé un [formulario en Inicio](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/2207e1b93944b1ba89b089681fa5b7a509362610) que carga la configuración, guarda los cambios sin recargar la página y vuelve a consultar los avisos.

De esta forma, tareas, entregas y exámenes de la agenda aparecen en el [listado de avisos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/642bd5cf5000fe5277d97b26c6476045ccbaffbc/backend/recordatorios.py) según su fecha y la antelación que el usuario haya guardado. Dejé siete días por defecto y añadí la validación del valor introducido, para que cambiar la preferencia en una cuenta no afectara a otra. Añadí [pruebas de persistencia, validación y filtrado](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/15beabf8e34e24870666ee9b90adf781cd40394b) y comprobaciones de la interfaz.

**Modo oscuro, navegación y diseño.** Implementé el [selector de tema](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/1fce859708f2d95b852f854550f08d5164e7af42) y guardé la preferencia en el navegador. Extendí el cambio a las pantallas de registro y acceso, además de Inicio, el horario, las tarjetas y los formularios. Ajusté el contraste de textos, bordes y controles, reorganicé la navegación en un menú lateral y adapté anchos y espacios para pantallas pequeñas. Añadí pruebas para comprobar que el tema se restablece al volver, que los controles aparecen en las vistas correspondientes y que el panel se adapta al espacio disponible. Referencias: [ajustes de contraste](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/959fea874b79b15dd16a1329d004368430ac9489), [menú lateral](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c1e5158be0e0b466747181784370c94aaa5ce59b) y [pruebas del tema](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f32191dfa7e3dd6c540dee7da4b87513e09fbdce).

**Imagen de perfil.** Añadí el selector de avatar con [un catálogo de banderas con búsqueda](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/4c676ef5d0063a8365f55c9c16797cff118f7edb) y después cambié su representación a imágenes y ajusté la búsqueda para admitir texto con o sin tildes. Incorporé un catálogo de escudos de seis competiciones, la consulta desde Flask con caché, la selección por liga y el guardado de la opción elegida. Diseñé el diálogo para ambos temas y para móvil. Añadí pruebas de búsqueda, selección, restablecimiento y respuesta en caso de fallo de la fuente de escudos. Referencias: [banderas como imagen](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/192d9d9e6c0f5b6ef73e6edddbd0acb627f5fa33), [servicio de escudos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/b8109931e82207cd82a1355cba227ce1d81a8974) y [selección y guardado](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/bd6ea324955af06042a8c07ea60759e23a9d32d5).

##### Juegos y mantenimiento

**Ajedrez diario.** Desarrollé el tablero de retos con selección de pieza y casilla, pistas, comprobación de la jugada, reintento y seguimiento del progreso. Amplié el reto a cinco ejercicios y lo trasladé a una sección propia. Integré la consulta de puzles a través de [una ruta de Flask](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/72add97c8294d680560b14ff8866bffa7e9562b2) y añadí [posiciones de reserva](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/dda5f0212e11d2bc66097d2a59c08c2c8bbb8fb7) para poder seguir jugando si falla el proveedor externo. Corregí problemas de inicialización que dejaban el tablero en blanco y añadí pruebas para la carga, los ejercicios y los fallos de red.

**Sudoku, 2048 y Simon.** Añadí los tres juegos a la interfaz. En Sudoku implementé el tablero diario, el guardado del progreso y la comprobación en el servidor; ajusté la validación para que pudiera [aceptar otra solución válida](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/2b21c4705b115149d4fb20c1546327d47e59e69c) que respetase las pistas. En 2048 trabajé en el movimiento y fusión de fichas, la puntuación y el reinicio. En Simon añadí la secuencia, las rondas, la comprobación de la respuesta y el guardado local.

Preparé [las rutas de Flask](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c3bfa42dab5239f81b68919b45162832744b02d8), la [lógica en JavaScript](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/26d0d647d4166335271f21b4a42776e4bb88473c) y pruebas de la API y la interfaz. Pablo (HeliosRH) amplió después el [sistema de récords](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/3b2656786fd0af5570718e9cb86a58ca33c72b0f) de los minijuegos. Corregí también la ejecución de Jest para [incluir las suites de juegos en la batería general](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/36a2f93ec97a2bd26f1b3c0c8b0be6144e414c92).

**Correcciones y mantenimiento.** Además de añadir funcionalidades, corregí casos que aparecieron al usarlas juntas: evitar asignar a una materia una entrega sin vínculo, limpiar selecciones de asignaturas borradas y sumar la duración real de una sesión corta en vez de contarla como una sesión completa.

A raíz del hallazgo L-06 añadí límites y validaciones a los nombres de asignaturas, manejé su alta desde el horario y evité duplicados dentro de una cuenta. Escribí regresiones para evitar que esos fallos volvieran al editar asignaturas o regenerar el plan. Referencias: [actividades sin asignatura](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/05d2b856301867e00c10f85ce428a430ea5a45f3), [cálculo de la duración real](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/39df9c6d87ef0de938b83e561cc4dcf158c2eea5) y [altas duplicadas desde el horario](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/7ce29e0800715c5d81f6e7bc9354be27291aa5b7).

<a name="joaquin-71-rtf"></a>

**Notas técnicas de los cambios en Inicio y en los juegos.** En el [registro del plan semanal](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/a3c863f9cc621ef7708bd3e78a98ac6bf54be56c) dejé explicado que Inicio reutiliza el último plan del navegador, cómo se muestra el estado vacío y a qué pantalla lleva «Ver plan completo». En las notas de ajedrez distinguí el [error de sintaxis que dejaba el tablero en blanco](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/9a5307fcdd76bcce2f8171cbb9902247dbae41db) de la [caída del proveedor externo](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/6ed0353c2750501b32450a6b6bc7c8ddeb899173), con su corrección y comprobación correspondiente.

**Reglas de los minijuegos y decisiones de interfaz.** En el [registro de Sudoku, 2048 y Simon](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/7b7c21ebc5268c613e5206f650617c07beacaf77) anoté qué se resolvía en Flask, qué funcionaba en el navegador y qué pruebas se habían añadido. Actualicé la documentación cuando el servidor de Sudoku empezó a [aceptar soluciones alternativas válidas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/427f4ff2e00f4ff38b1b93fad350c9a46cdf4f32). En el [registro del tema claro](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/e5eff17b8c40e6552ccd0666b80e81acd5f363ef) detallé la nueva paleta, los indicadores de foco y el mantenimiento de los colores de error, éxito y aviso. Dejé la revisión visual como pendiente en lugar de darla por hecha.

#### Revisiones técnicas formales · Trabajo como revisor y como representante del Planificador

**RTF que hicimos a UniMovil.**

Preparé la revisión de UniMovil. Según el [acta del 30 de noviembre](../rtf/Acta_RTF_UniMovil_Revision_Documental.md), ejercí de **jefe de revisión y registrador** y **Yong Sheng Zhou Zhou** participó como **revisor**.

En la revisión documental contrastamos las evidencias de los sprints 1 a 9, los planes de sprint, la relación entre criterios y pruebas, la gestión de riesgos y la guía de demostración. El informe recogió seis hallazgos y el acta documentó también el seguimiento de las observaciones previas.

Registré el alcance, los acuerdos y lo que quedaba por comprobar. El dictamen del acta actualizada fue de aceptación con cambios. Las correcciones del producto las hizo y verificó el equipo de UniMovil. La documentación está reunida en la [RTF documental, apartado 3.2](#rtf-documental-de-unimovil).

**RTF que nos hizo el Grupo 4.**

Me reuní con **David Peñaranda Ortega y Jaime Martin Berges** como **único representante del Planificador en esa reunión**. Presenté nuestro producto, recibí sus observaciones y respondí en nombre del equipo.

Revisamos los 19 hallazgos: qué observaciones aceptábamos, cuáles requerían un matiz y qué comprobaciones había que hacer después. Entre otras cosas, se habló de los estados que no coincidían entre issue, ficha y wiki, de la revisión por pares y del alcance real de las historias entregadas.

Preparé el [guion de defensa](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/43e2ff00919754229bdac7a8616babdaae732c63), publiqué el [acta](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/26a145dd22c56ceebaa7641f1526e60ce70d4f54) y organicé una [guía de resolución de los 19 hallazgos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/6522577c0f4e2ed44fce7af27f18ae089b0dfb17) con una acción y una comprobación para cada caso. Representar al equipo y organizar el seguimiento fue mi responsabilidad; la resolución de todos los puntos fue trabajo repartido.

<a name="joaquin-71-entrega"></a>

#### Sprint Final · Scrum, memoria, pruebas y preparación de la entrega

##### Scrum, alcance y riesgos

- **Reviews, retrospectivas y plannings.** Colaboré en la preparación de la review y la retrospectiva del Sprint 3 y en la revisión posterior de la documentación de los sprints. Recuperé los registros de la wiki para la memoria y ayudé a separar qué se había seleccionado, qué se pudo mostrar y qué pasó al sprint siguiente. Preparé y alineé los backlogs de los Sprints 1 a 5. En el Sprint 2 [contrasté de nuevo las fechas y el alcance con la wiki original](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f149352014dc2abf20b309f7e131ec2b87bcb5b4): se completaron registro, inicio de sesión y To-Dos, mientras que las dos HU de asignaturas siguieron en progreso. Amplié la [reflexión sobre cómo ajustamos el trabajo entre sprints](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/534250c831e94be9e43b8bdac9f0ee9822c14d23) a partir del texto inicial de Andrés. Incluí el impacto de los exámenes sobre la capacidad, el paso del horario de clases al calendario de estudio y los controles propuestos en retrospectiva que no llegaron a concretarse en el planning.

- **Evolución y alcance del backlog.** Documenté el caso de la [evolución de HU27](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Evoludci%C3%B3n-del-product-Backlog-%28pendiente-de-revisi%C3%B3n%29): la lista inicial se amplió en el catálogo con el filtro y la búsqueda, pero en la versión que revisé solo funcionaba el filtro por estado. La búsqueda la [completó Antonio más adelante](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/dbb464c9c267b4e22e73d20352a8ed7e6fcfd97f). Corregí el [requisito RF15](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/dfb0e74bee1d11676cb02b5a6af32635cd6a6b7a) para que no prometiera la búsqueda por título. Preparé el [documento de historias que quedan fuera de la entrega](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/dad11cbbf4c262ad85e19081fe3f8e80c7d3d47e) para distinguir estadísticas de horas realmente estudiadas y accesibilidad de las funciones que sí se entregan. No conté como descartada una historia ya absorbida por otra.

- **Riesgos y estimaciones.** Actualicé el [seguimiento por sprints en la wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Gesti%C3%B3n-del-riesgo/_history) y colaboré en pasar esa información a la memoria. Reuní los ejemplos de selección inicial, trabajo finalizado y arrastres en la [reflexión sobre estimaciones de los cinco sprints](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/65483cf4edb49ce28301cbc07d101ed2c1df692c). Mantuve separada la capacidad disponible del equipo de la duración natural del sprint y de la estimación de esfuerzo de cada HU.

##### Pruebas, anexos y cambios de Inicio

- **Código y pruebas en la memoria.** Revisé el apartado técnico para indicar qué cubre cada suite, cómo reproducir las ejecuciones, a qué versiones corresponden los resultados y qué faltaba comprobar en la candidata. Documenté el [caso de la base de datos antigua](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/b1b5f33db89a3b9a7443b406d901f6fc0ba64067) para explicar cómo comprobamos que una actualización conserva un To-Do marcado y la dificultad de una asignatura. Ajusté además las [pruebas de edición de asignaturas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/4e996cb94b2bc753661749dc9c7e6cff88ce7ecb) al comportamiento del selector de color automático. En el acceso retiré el [enlace de recuperación que no realizaba ninguna acción](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/642bd5cf5000fe5277d97b26c6476045ccbaffbc); no se presentó como una recuperación de contraseña implementada.

- **Organización y revisión de anexos.** Preparé la [guía del Sprint Final](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/71afe39b8b328c2b9cf9e389a8bb32c5b976f55f), el [índice de evidencias](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/642bd5cf5000fe5277d97b26c6476045ccbaffbc/docs/entrega-final/Indice-de-evidencias.md) y la [lista para verificar la release](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/642bd5cf5000fe5277d97b26c6476045ccbaffbc/docs/entrega-final/Verificacion-de-la-release.md). Incorporé el informe documental y el acta de UniMovil a la memoria, separé las dos RTF que hicimos de las dos que recibimos y anoté lo que seguía faltando. Revisé enlaces, documentos duplicados, instrucciones de pruebas y acceso a los anexos, y documenté [los pasos de despliegue y comprobación](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/5b83a169101dae34a3787e2328d78d1566089169) sin dar por publicado lo que todavía era una guía.

- **Simplificación de Inicio.** Retiré las tarjetas del catálogo de módulos sin quitar la navegación a las funcionalidades ni el resumen del plan semanal. Andrés actualizó después la prueba del panel para que comprobara el resumen en vez de exigir las tarjetas retiradas. [Cambio de Inicio](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c1aaf63882503e9970d2901913728726774e0bc9) · [Actualización de la prueba](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/d135b94c8301b6191402a704e6689343c9ae59f5)

- **Decisión sobre el despliegue.** Participé en la decisión conjunta del equipo de no desplegar la aplicación en un servidor por el momento. La [guía de despliegue](../referencia/DESPLIEGUE_GRATUITO.md) queda como referencia si retomamos esa opción más adelante. Esta decisión se refiere al alojamiento de StudyPlan, no a la entrega del proyecto mediante una release en GitHub.

- **Instrucciones de arranque para la evaluación.** Incorporé una [guía de ejecución local en el apartado 2.8](#cómo-ejecutar-studyplan-en-local). Dejé por escrito cómo descargar la versión de entrega, instalar las dependencias y arrancar en Windows, macOS o Linux, además de la URL que debe abrir el profesor y el primer acceso con una cuenta de prueba. Así se puede evaluar la aplicación sin depender de un despliegue público.

- **Cierre del Sprint Final.** Reuní en [una página](Cierre-del-Sprint-Final.md) lo que planeamos, lo entregado, lo que quedó fuera y lo que aprendimos. Usé HU27 y HU41 como ejemplos, enlazando los cambios y las pruebas que documentó Antonio. También distinguí el objetivo interno del 15 de diciembre, la entrega oficial del 18 y el aplazamiento del alojamiento público.

- **Entrada rápida para el profesorado.** Añadí al comienzo de la memoria los accesos al arranque local, al alcance entregado, a las pruebas y a las aportaciones. Para que el tablero privado no bloqueara la revisión, preparé un [extracto con issues públicas](Extracto-del-tablero.md) y comprobé que esas issues se podían abrir sin iniciar sesión.

- **Coherencia de la documentación de `main`.** Con ayuda de ChatGPT contrasté la memoria con los documentos de sprints, historias, riesgos, pruebas, revisiones y manuales. Actualicé las diferencias de alcance y arranque, y separé las guías de trabajo de las evidencias del cierre. Los informes y las actas originales quedaron intactos.

- **Portada de la wiki y ruta de evidencias.** El 6 de diciembre convertí la [portada de la wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Home/8df25a69ff5ccde2027aa08937fe04c8d6376699) en una guía de lectura: tabla con las fechas y el resultado de cada sprint, enlaces a los backlogs y accesos al catálogo, riesgos, estimaciones, aplicación y revisiones recibidas. El 8 de diciembre añadí [«Leer antes de entregar»](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Leer-antes-de-entregar/2aa3bac0177a8f71dbb58ec406c6d38a4ad16e3b) para relacionar los apartados exigidos con las evidencias del repositorio y publiqué también en la wiki la [lista de verificación de la release](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Verificaci%C3%B3n-Release/847c5c5fbcf8a4b1853fc9a3b06959ff06d55836). Esa lista indicaba que los resultados debían asociarse a una revisión concreta; no daba por comprobada la etiqueta final.

- **Review y retrospectiva de cierre.** Redacté el balance del último sprint a partir de los cierres de HU27 y HU41 y de las evidencias de la entrega, sin presentarlo como un acta de reunión. Mantuve el formato de los sprints anteriores y cerré ambos textos con una conclusión del proyecto: qué quedó verificado, qué falta para acreditar la entrega y qué limitaciones tuvo la revisión por otra persona. Lo dejé reflejado en la [review](Sprint%20reviews.md#sprint-final), en la [retrospectiva](Sprint%20retrospectives.md#sprint-final) y en el [balance del sprint](Cierre-del-Sprint-Final.md).

- **Organización de la documentación para la entrega.** Organicé los documentos de Scrum, las revisiones técnicas y los materiales de apoyo en carpetas. Preparé un [índice de documentación](../README.md) que explica qué hay en cada una y qué no es necesario revisar por separado, y actualicé los enlaces sin cambiar el código ni las pruebas.

- **Publicación de la release Provisional.** El 14 de diciembre publiqué en GitHub una [versión de prueba de StudyPlan](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/releases/tag/provisional) con la etiqueta `provisional`, apuntando al commit `e0a6861`. La marqué como *pre-release* para distinguirla de la entrega oficial. Adjunté el [ZIP limpio](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/releases/download/provisional/StudyPlan-Provisional.zip), preparado con ayuda de ChatGPT, y dejé indicado en las notas que hay que usar ese fichero en lugar del ZIP automático de GitHub. El paquete se comprobó desde una extracción sin base de datos en Linux: arranque, registro, inicio de sesión y guardado de un To-Do, además de 219 pruebas de Python y 171 de Jest superadas.
- **Comprobación del Sudoku si falla la conexión.** Detecté que al pulsar «Comprobar» el juego mostraba «Failed to fetch» si no podía conectarse con Flask, y revisé el fallo con ayuda de ChatGPT. Dejé la validación del servidor como primera opción y añadí una comprobación en el navegador cuando falla la petición y el tablero del día ya está cargado. La comprobación local conserva las pistas y valida filas, columnas y bloques. Añadí cuatro pruebas para cubrir la desconexión, un tablero válido, uno lleno con repeticiones y un error devuelto por el servidor. Pasaron las 175 pruebas de frontend. [Corrección y pruebas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/494dbdfb01ba228c71126b3a78f8fcc01f3925c6)

##### Redacción y montaje de la memoria final

Revisé con ayuda de ChatGPT los cuatro hallazgos que quedaban abiertos. En el [seguimiento de las RTF](../rtf/Seguimiento.md) documenté la confirmación de las cinco fichas y los motivos para cerrar por excepción la repetición de los controles de calidad y la atribución de dos decisiones históricas.

Empecé incorporando al documento los apartados del enunciado. Después trabajé con los materiales que ya teníamos en la wiki y con los textos de mis compañeros. Mi parte consistió en reunirlos, contrastar las versiones y completar los puntos en los que faltaba explicar una decisión o aportar una evidencia. [Estructura inicial de la memoria](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/dd8fa62)

**Mi aportación a la memoria, por apartado:**

###### 2. Scrum y repositorio

Trasladé de la wiki a la memoria los backlogs de los sprints 1 a 5 y la definición de «Terminado». Para cada sprint reuní el objetivo, el trabajo comprometido y el resultado de la review. [Integración de los cinco sprints](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/5394f4f)

Aclaré cómo seleccionamos las historias, ordené la documentación del Sprint 4 y amplié la reflexión iniciada por Andrés sobre los ajustes entre sprints. Redacté también el 2.8: enlacé los doce documentos de entrega y utilicé HU07 para enseñar cómo seguir una historia desde el planning del Sprint 4 hasta la review del Sprint 5. [Selección de historias](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/e7c6f73) · [Planificación entre sprints](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/534250c) · [Guía del repositorio](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/8d10e84)

En el 2.1 ajusté la frase sobre el aplazamiento de la presentación del Sprint 2 para expresar en primera persona del plural el recuerdo del equipo. [Ajuste de redacción](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/5f942d42d8f93356f13646168358254fefb11c5f)

Contrasté la etiqueta del Sprint 4 con el historial del Sprint 5 para situar el horario de clases (HU05) y la generación del plan (HU07) en sus respectivas entregas. Anoté el resultado de las 112 pruebas de la etiqueta y aclaré en los criterios de aceptación cuándo una materia puede recibir más minutos que su objetivo semanal. [Contraste entre sprints y criterios del plan](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/9182d4aa7f2cf11a067d2aebd1622e178e098bdd)

Incorporé en el 2.8 una guía reproducible para descargar la versión de entrega, instalar las dependencias y ejecutar StudyPlan en Windows, macOS o Linux. Incluí la URL local, la creación de una cuenta de prueba y las indicaciones sobre SQLite y el puerto 5000, de modo que el profesorado pueda evaluar la aplicación sin depender de un servidor público. [Guía de arranque local](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/301cb45a1506f39a097550c5f862b9cf75ac5951)

Para el cierre del Sprint Final añadí accesos rápidos al arranque, al alcance, a las pruebas y a las aportaciones; enlacé el balance del sprint y preparé un extracto público del tablero con issues accesibles. También contrasté la memoria con los documentos de sprints, historias, riesgos, pruebas, RTF y manuales, respetando los informes y actas originales y diferenciando las guías de trabajo de las evidencias de cierre. [Cierre y coherencia documental](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/65c57fcdd1070fe7258a9599347779ecf2f3fc0c)

Redacté la review y la retrospectiva del Sprint Final con el formato de los sprints anteriores, a partir de las evidencias de HU27, HU41, las RTF y la preparación de la entrega. Después las adapté para dejar claro que era el último sprint y cerrarlas con una conclusión del proyecto, sin presentarlas como actas de reuniones no acreditadas ni atribuirme los cambios de Antonio. [Balance inicial de cierre](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/40506257005f7b091e0f0fcfd75357cb6f5eefcb) · [Conclusión del último sprint](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/059db6c17fb087b74b3949a7ae9320310c8a5cce)

Organicé los documentos de Scrum, las RTF y los materiales de apoyo en carpetas y preparé un índice para facilitar la revisión, actualizando los enlaces de la memoria sin alterar el código ni las pruebas. Sobre esa estructura publiqué la prerelease `provisional`, apuntada al commit organizado, y adjunté un ZIP limpio distinto del archivo automático de GitHub. Con ayuda de ChatGPT comprobé el paquete desde una extracción sin base de datos: arranque, registro, inicio de sesión, guardado de un To-Do y ejecución de 219 pruebas de Python y 171 de Jest. [Organización documental](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/e0a686125f8c164389f80f03133e429e6dfed741) · [Publicación provisional comprobada](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/210c4b8aec9cc4b5c7100e5fd1b254ba33251cc0)

Corregí la explicación de HU18 en el Product Backlog: las estadísticas necesitan sesiones persistidas y su estado de realización (HU14), no las funciones de editar o replanificar sesiones (HU10 y HU15). Así queda claro qué trabajo hace falta para medir lo realizado, en vez de contar las horas solo planificadas. [Corrección del backlog](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/ee5c7b78f196e611704cf17679dabd245c87fbbd)

Revisé el cierre documental de la memoria con una matriz de evidencias por sprint y contrasté el estado de los controles de las RTF. Después dejé registradas las cinco confirmaciones individuales, el cierre por excepción de la repetición de los controles y de dos decisiones históricas de riesgos, y corregí la atribución de la revisión de UniMovil para distinguir mi papel como jefe de revisión y registrador del de Yong Sheng como revisor. En la misma revisión reorganicé la navegación con un índice enlazado, accesos a las historias y a las fichas, y corregí los enlaces que todavía no llevaban a su evidencia. [Contraste de las RTF y evidencias](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/32d5ad5fc7052ef92001dc9a68488f3ae755c1e9) · [Cierre, autorías y navegación](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/fce9d3ab319742a20d28ccc0195499ab94817417) · [Enlace histórico de la ficha de Pablo](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/609bf121f8ab732e01dc1c5014b7b8b7b0332f3f) · [Accesos finales del índice](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/6354446f5864d070c89247394958e3e43b4d4ade)

###### 3. Riesgos y revisiones técnicas

Incorporé el material de riesgos de la wiki. Para el 3.2 reuní las revisiones realizadas y recibidas, identifiqué los informes y actas pendientes en aquel momento y agrupé los documentos de UniMovil bajo [una sola entrada del apartado 3.2](#rtf-documental-de-unimovil), para consultar los hallazgos y sus acuerdos en el mismo sitio. [Traslado desde la wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/5394f4f) · [Seguimiento documental de las RTF](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/98454a2)

Expliqué por qué priorizamos cinco riesgos y qué respuesta preveíamos para los otros cinco. En el seguimiento del sprint final relacioné el reparto de horas y el borrado de asignaturas con sus pruebas, y señalé que la revisión entre compañeros estaba pendiente en ese momento. [Valoración y seguimiento de riesgos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f49afca645946124e8f186296c0919c1add8f46b)

Documenté después cómo quedó G5-08: para una reserva de 95 minutos, el plan mostró el tiempo adicional en una semana amplia y un déficit de 35 minutos en una semana de una hora. Dejé constancia de las 23 pruebas de Python y las 19 de Jest superadas y de que el equipo aceptó integrar el cambio sin revisión por pares. [Resultado y cierre de G5-08](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/544904df6d8494bd79b859564213e44247b25dd8)

Enlacé la PR #91 de UniMovil y dejé constancia del cierre de la RTF tras la verificación de las correcciones por su equipo. [Cierre de la RTF de UniMovil](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/0b1c82753376136a63ec9abdedb2e761694d3451)

En el 3.2 y en el índice de RTF dejé [una sola entrada para UniMovil](#rtf-documental-de-unimovil), con el informe documental de los sprints 1–9 y el acta de esa misma revisión. Retiré de `main` la copia del acta inicial y ordené las referencias de las fichas para que remitieran a la misma entrada sin repetir los documentos. [Actualización del expediente](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/187c6f684ccb6aa8a3fc5f3c596c63b6751ade45) · [Enlaces unificados en la memoria](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/342ab8b39732e01042116c38c821745a4c0dc160)

###### 4 y 5. Estimaciones, código y pruebas

Colaboré en integrar la reflexión sobre estimaciones con ejemplos de los sprints. Redacté cómo elegimos los casos de prueba del motor, de las rutas de Flask y de la interfaz. Usé el ejemplo de una asignatura que pide 600 minutos cuando solo caben 420, y señalé que una prueba de ajedrez pasaba en Jest aunque no comprobara el mensaje de error. Dejé los comandos para repetir las pruebas y expliqué qué medía el 94 % de cobertura de Python. [Redacción de la estrategia de pruebas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/292b436)

También precisé a qué versión pertenecían los resultados e incorporé el caso de la base de datos antigua para explicar qué datos debían conservarse tras una actualización. [Integración de las estimaciones](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/5394f4f) · [Resultados por versión](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/7ccecbb) · [Caso de actualización](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/b1b5f33)

Documenté la corrección del Sudoku cuando «Comprobar» no podía conectarse con Flask. Mantuve la validación del servidor como primera opción y añadí un fallback en el navegador para el tablero diario ya cargado, conservando las pistas y comprobando filas, columnas y bloques. Dejé cuatro pruebas para distinguir la desconexión, un tablero válido, uno completo con repeticiones y un error devuelto por el servidor; la batería de frontend quedó en 175 pruebas superadas. [Corrección y pruebas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/494dbdfb01ba228c71126b3a78f8fcc01f3925c6) · [Registro en la memoria](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/6d6c64373443d59bee46a18ad1a1059c4dae0866)

###### 6. Uso de IA generativa

Redacté cómo utilizamos la IA para aprender las tecnologías, generar código y preparar documentación. Expliqué mi uso de ChatGPT con un ejemplo de revisión de datos y preparé la tabla para que cada compañero pudiera indicar su herramienta. [Redacción del apartado](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/8534b72) · [Herramientas por integrante](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/9023f5a) · [Ejemplo personal](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/807f0af)

En el apartado 6.5 expliqué cómo concreté las reglas de fechas de HU04, qué implementación y pruebas pedí a ChatGPT y cómo contrasté sus sugerencias con las fichas y la memoria. Uno de los problemas detectados fue que el apartado 2.6 solo tenía título. Para UniMovil acoté la revisión documental a los sprints 1 a 9, expliqué el apoyo de la IA en la revisión del código y la redacción de observaciones y recogí en el acta los acuerdos de la reunión.

[HU04, pruebas y RTF](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/fccffedd3d9db6643c9c7d2aa9b0e7eeaa6cd37c) · [Revisión de las historias y de la memoria](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/9ae88a37f90855f6b4df59f753671eceaaf0f5ee) · [Criterios de HU04 y papel en la revisión](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/a2ad112f6dcb24d7753e52ea7177c8cbf0822098) · [Uso de ChatGPT y acuerdos de UniMovil](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/0ca9803558f58e17269433b09bbebeda04269620)

Expliqué cómo usamos ChatGPT para agrupar por persona y sprint las evidencias del apartado 7 y cómo volvimos a los commits, las issues, la wiki y las actas para distinguir las aportaciones en tareas compartidas. [Recopilación y contraste de las aportaciones](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/e3efd7fe9144e4d2f674fbc23e1a5a2189811bbb)

Añadí al 6.5 [dos consultas reales a ChatGPT](#dos-consultas-para-entender-el-proyecto): una sobre si se usaba una API para validar la fecha y otra sobre cómo reunir evidencias en la memoria. Resumí las respuestas y las vinculé con los cambios de HU04 y la documentación del Sprint 2. También quité la frase que dejaba pendiente confirmar el uso de IA de Antonio, porque él ya había documentado sus herramientas. [Consultas incorporadas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/187c6f684ccb6aa8a3fc5f3c596c63b6751ade45) · [Referencia de IA corregida](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/ee5c7b78f196e611704cf17679dabd245c87fbbd)

###### 7. Aportaciones individuales

Preparé y organicé por sprint los apartados de los cinco integrantes. Para documentar el trabajo de los compañeros enlacé sus cambios y, donde faltaba evidencia individual, indiqué qué constaba en el historial.

En mi apartado añadí pruebas de regresión y decisiones de Product Owner, con enlaces a los cambios originales. Mi aportación aquí fue redactar y contrastar el relato de cada persona; la autoría de las funcionalidades y pruebas corresponde a quienes figuran en cada caso. [Organización por sprints](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/7431158) · [Desarrollo de los apartados de Antonio y Yong Sheng](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/b74f544) · [Evidencias de mi trabajo como Product Owner](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c38d057)

Amplié mi ficha con casos concretos de objetivos semanales, exámenes, bloqueos, recordatorios, minijuegos, avatar y regresiones de asignaturas y horarios. Al contrastar el historial respeté el trabajo compartido: indiqué que Pablo había desarrollado el horario inicial, que Andrés amplió los recordatorios y actualizó la prueba de Inicio, y que Antonio completó después la búsqueda de To-Dos. [Ampliación y contraste de las pruebas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/6dfec589fe69bed0a9d641c78c1d331a49bb4739)

Detallé también mi trabajo documental por sprint: la propuesta inicial y el tablero, la guía del prototipo de To-Dos, las primeras páginas de la wiki, el registro de pruebas y pendientes del Sprint 3, los documentos técnicos y el análisis INVEST, y los seguimientos de interfaz, minijuegos y evidencias del Sprint 5. En cada caso distinguí lo incorporado de lo verificado y mantuve separada mi documentación del desarrollo realizado por otros compañeros. [Detalle documental por sprints](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/43bff0c1149fc100e02ba77a4b3f46187ace8863)

Contrasté el historial de los récords de los minijuegos y corregí la ficha de Pablo para respetar su autoría exacta: él añadió el mejor tiempo de Sudoku, la puntuación máxima de 2048 y la visualización y actualización del récord de Simon, cuyo guardado ya existía antes; después incorporó la animación al superar una marca. [Corrección de autoría](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/dfe5ed9e54fc58b439c2808e8d4ac7949b88d1d3)

Dejé constancia de mi participación en la decisión conjunta de aplazar el alojamiento público, distinguiéndola de la entrega del proyecto mediante una release de GitHub y conservando la guía de despliegue como referencia futura. [Decisión compartida sobre el despliegue](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/2acc8772f973f9492fd40f8c435d10990b4bd8f5)

##### Documentación para quienes continuaban el desarrollo

Al escribir la primera referencia de la API separé las páginas que abre el navegador de las operaciones que usa JavaScript para consultar o cambiar datos. Para cuentas, To-Dos y asignaturas recogí las rutas y sus respuestas, incluidos los errores que debía manejar la interfaz. Dejé también un apartado sobre funciones que en esa versión todavía carecían de API. Esa distinción permitía consultar una historia del backlog y ver qué parte se podía probar ya contra Flask. [Referencia de la API en esa versión](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/ba9a69a)

En la preparación de la memoria también trabajé en que otros pudieran revisar nuestras afirmaciones. Documenté el uso de IA generativa y cómo registrar la comprobación de sus resultados. Para las pruebas, enlacé desde el índice la explicación de los casos, la cobertura medida y sus límites. Así, al leer un porcentaje en la memoria, se podía llegar a la ejecución a la que correspondía y consultar qué código entraba en la medición. [Uso de IA y verificación](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/b14b7cd) · [Apartado de pruebas y cobertura](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/b73fbae) · [Acceso desde el índice](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/9cd704e)

##### Cómo preparé el seguimiento de la revisión y la entrega

Después de recibir la revisión técnica del Planificador, preparé una guía para trabajar los 19 hallazgos. El orden importaba. Propuse acordar en la reunión quién se ocupaba de cada hallazgo grave y preparar la base de datos de pruebas antes de tocar la lógica. Para las incidencias funcionales indiqué qué caso había que repetir y qué resultado convenía guardar. Así el equipo tenía una forma concreta de decidir, punto por punto, cuándo podía dar una corrección por comprobada. [Guía de resolución de los 19 hallazgos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/6522577c0f4e2ed44fce7af27f18ae089b0dfb17)

También documenté una parte de la entrega que al trabajar en local apenas se ve. Para que otro compañero pudiera preparar la aplicación en PythonAnywhere, dejé el ejemplo del fichero WSGI que carga Flask y expliqué dónde buscar el registro de errores si la web devolvía un 500. Dediqué un apartado a SQLite porque actualizar el código y conservar los datos de la demo son dos tareas distintas. Ahí indiqué dónde se crea `todos.db`, qué revisar antes de actualizar y cómo hacer una copia mientras la aplicación puede estar escribiendo. [Configuración de Flask y conservación de los datos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/85786cc2f99ae9fd9f585f3c300993de18691e2b)

<a name="joaquin-71-pruebas"></a>

#### Pruebas que añadí para casos concretos

##### Bloqueos, recuperación del plan y duración de las sesiones

Al probar el plan semanal separé dos preguntas que parecían la misma. La primera era si el algoritmo respetaba un bloqueo. Para comprobarlo, reservé una franja de un día y escribí un caso que dejaba libre esa misma hora al día siguiente. También comprobé que el horario mostraba el motivo del bloqueo.

La segunda era qué ocurría cuando el navegador enviaba esa información a Flask. Ahí añadí casos para una petición válida, otra con bloqueos incorrectos y otra sin sesión iniciada. Tener pruebas en ambos sitios permitía localizar si el fallo estaba en el cálculo o en la ruta que lo invocaba. [Casos del motor](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/abf14a5) · [Casos de la API](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/9555b02)

**Cuadrícula de bloqueos.** En Jest comprobé que, al cambiar la fecha inicial, cambian los siete días de la cuadrícula. También probé que no se guarde un bloqueo con las horas invertidas o sin motivo, que al borrarlo la franja vuelva a quedar libre y que el motivo escrito se muestre como texto. Esto cubre las acciones de edición que no se comprueban al mirar únicamente el horario final. [Pruebas de la cuadrícula](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f0b79589eea0f754d4c8341779cbf7c7068ecff4)

En la interfaz probé dos situaciones que dejaban al estudiante en puntos de partida distintos. Si ya tenía un horario y fallaba el intento de generar otro, debía seguir viendo el anterior. Si abría la aplicación con un horario guardado al que le faltaban días, restaurarlo habría dado la impresión de que estaba viendo la semana completa. Escribí una regresión para cada situación.

Añadí otra para el resumen de horas: preparé sesiones de distinta longitud y comprobé la suma de sus minutos reales. Así quedaba cubierto el caso de la última sesión corta, que en el calendario ocupa una tarjeta igual que las demás. [Regeneración fallida](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/8a854de) · [Semana incompleta](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/b285c85) · [Total de horas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/3e4b619)

**Corrección del generador de horarios (18 de diciembre, después de la entrega).** Al volver a abrir el planificador, el navegador podía recuperar una semana ya pasada. Si la fecha de inicio tenía más de siete días de antigüedad, Flask rechazaba la petición y la interfaz ocultaba el error. Por eso parecía que el botón «Generar horario» no respondía. [Corregí la recuperación del plan](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/edac9404694308e428c5327bfeee6d1cb3967a66) para que, si la semana ya ha terminado, el formulario proponga la fecha de hoy en Madrid y conserve las demás preferencias. También hice visibles los errores al generar el horario.

Añadí dos pruebas de regresión en `tests/plan.test.js`. Una comprueba que al recuperar una semana caducada el formulario y el calendario muestran la fecha de hoy. La otra verifica que el mensaje de error de Flask queda visible. En la comprobación del ZIP de la versión 1.0.1 pasaron las 219 pruebas de Python y las 177 de Jest.

##### Pruebas de objetivos, formularios y datos de usuario

**Objetivos que no coinciden con la duración de una sesión.** Añadí un caso con un objetivo de 95 minutos y sesiones de 60: la suma debía quedar en 95, no redondearse a 120. Separé ese caso de otro en el que el plan debía dar tiempo a una actividad sin asignatura. También comprobé con dos materias que, una vez cubiertos sus objetivos, los huecos restantes se repartieran según sus prioridades. Para G5-08 añadí comprobaciones en Python y Jest: una verifica los minutos calculados y la otra el texto que distingue el objetivo, lo asignado y el tiempo adicional o pendiente. [Objetivos exactos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/0e7a1a6c8f9e63e9e2f5a38e92fa3c060740d2df) · [Objetivos y sobrante](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/b43c5066a9a0e4df4688b4713e2554cde2e1fcf3) · [Regresión G5-08](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/003b9b0ea257be8e67011ea1a540d3590c4e670b)

**Exámenes: lo que pide el formulario y lo que admite Flask.** Añadí pruebas para rechazar un examen sin asignatura, asociado a la materia de otra cuenta o enviado con un objetivo semanal propio. En el formulario verifiqué que el aviso explicara dónde cambiar las horas semanales y que el código lo mostrara solo cuando el tipo es «examen». Así se distinguen los controles de la pantalla de la regla que también debe aplicar el servidor. [Casos de la API](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/b43c5066a9a0e4df4688b4713e2554cde2e1fcf3) · [Campos del examen](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/87bf2ea8f3c18dfa8b08e3c7e75b62358b00278e) · [Aviso contextual](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/a319975ed10cbf6911e284a249382039519320af)

**La antelación de los avisos cambia lo que se muestra.** Preparé dos entregas, una a tres días y otra a diez. Al guardar una antelación de tres días debía aparecer una; con catorce, las dos. En la misma batería comprobé el valor inicial de siete días, que cambiar una cuenta no afectara a la otra y que la API rechazara valores como decimales o cadenas en vez de guardarlos. Son pruebas de mi ampliación sobre los recordatorios iniciales de Andrés. [Pruebas de configuración y filtrado](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/15beabf8e34e24870666ee9b90adf781cd40394b)

##### Pruebas de los juegos y la personalización

**Ajedrez con el servicio externo simulado.** En Python probé por separado una jugada correcta, una incorrecta y un puzle que no existe. Comprobé también que la carga devuelve cinco ejercicios sin incluir la solución y que volver a pedir el reto del mismo día aprovecha la caché. Después simulé una caída del proveedor y comprobé que se entregaran cinco posiciones de reserva. Esa prueba comprueba la respuesta de Flask; no sustituye la comprobación del mensaje de error en pantalla. [API y caché](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/390fe8ade10573c7bfc69ebe1fe9503347cc935a) · [Respaldo sin conexión al proveedor](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/baeb5fd865ae25d1e9b5af2b28582df0aa29acbf)

En Sudoku preparé siete pruebas de backend. Entre ellas comprobé que el reto diario fuera reproducible, que la respuesta inicial entregara el tablero sin revelar la solución y que el servidor distinguiera entre un tablero válido y uno en el que el jugador había cambiado una pista original. Esto último era importante porque una cuadrícula puede cumplir las reglas del Sudoku y aun así corresponder a otro ejercicio. [Pruebas del Sudoku diario](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/679b452)

**Comprobaciones de la interfaz de minijuegos.** Además de las pruebas del servidor de Sudoku, dejé una batería en Jest con respuestas simuladas: comprueba que Sudoku dibuje 81 celdas y consulte su ruta, que 2048 conserve un tablero de 16 celdas tras reiniciar y que Simon muestre cuatro botones de colores y arranque en la primera ronda. Son comprobaciones básicas de la interfaz, no una prueba completa de todas las reglas de cada juego. [Pruebas de los tres minijuegos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/a14ebf50ed04e997f7247edd09094008fc7d59d4)

**Avatar y catálogo de escudos.** Probé que buscar «Espana» permita elegir la bandera de España, que las preferencias de dos cuentas no se mezclen en el mismo navegador y que volver a la inicial borre la bandera guardada. Para los escudos simulé la respuesta del proveedor: dos consultas a la misma liga debían reutilizar la primera respuesta. Añadí además los casos de liga no admitida (400) y proveedor no disponible (503). [Banderas y separación por cuenta](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/696b17e7f52c415cbe168da9d3c0547ae54c347c) · [Escudos: caché y errores](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/b06642624364cbf2229dc32fbaa52989ebb8e5bf)

##### Un fallo que apareció al integrar dos módulos

Desde el horario se podía dar de alta una asignatura al crear o editar una clase. Probé el caso en que se intenta solapar una clase nueva de Química con otra de Física y, al editar una clase del martes, moverla al mismo hueco ocupado del lunes creando Biología. En ambos casos debía rechazarse la operación sin dar de alta esas materias; después comprobé que solo seguía guardada Física y que la segunda clase permanecía el martes.

Este fue mi ajuste sobre el horario que había desarrollado Pablo. En otra regresión comprobé que «Álgebra» y el mismo nombre con mayúsculas, espacios y el acento escrito de otra forma cuentan como duplicado dentro de una cuenta, pero que otra cuenta sí puede guardar su propia «Álgebra». [Altas y ediciones rechazadas en horarios](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/8ff89451ff416c515f543385a1bd5512328848c5) · [Nombre único dentro de cada cuenta](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/7ce29e0800715c5d81f6e7bc9354be27291aa5b7)

**Renombrado de asignaturas y compatibilidad con los datos anteriores.** Al corregir el hallazgo L-06 probé qué ocurría si alguien editaba dos campos a la vez. Creé «Álgebra» e «Historia» e intenté cambiar «Historia» por « álgebra » y subir su prioridad en la misma petición. Comprobé que se rechazaba el nombre repetido y que Historia conservaba también su prioridad original.

Después reproduje un caso de una versión anterior: dos asignaturas de la misma cuenta que ya se llamaban «Historia» e «historia». Dejé que el usuario pudiera distinguirlas renombrando una a «Historia II», conservando los dos identificadores y los datos de la otra. Así se podían corregir los duplicados antiguos desde la aplicación sin perder ninguna asignatura. [Corrección y pruebas de regresión de L-06](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/a28170592d6813333efc2fd00bc646a76583742b)

##### Del plan generado a lo que ve el estudiante

Al conectar el plan semanal con la pantalla de Inicio, tuve que resolver qué vería el estudiante la segunda vez que entrara. Si ya había generado su semana, tenía sentido recuperar las sesiones guardadas y enseñarlas directamente. Lo comprobé con un caso de Probabilidad de 16:00 a 17:30. La prueba exige que aparezcan los siete días, que el resumen indique 1,5 horas y que, al volver a cargar el módulo, el contador siga en una sola petición al servidor.

Para quien entra por primera vez comprobé también que aparezca el mensaje de bienvenida al plan y que todavía no se dibujen tarjetas de días. [Sincronización de Inicio](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/ebcebbb46e1b05f3bb6a7e3b8a2f9c5ec3347c3c) · [Los dos casos de prueba](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/1a8e78af41c3cf132d2cdb031d5640109325a633)

Al revisar cómo ejecutábamos las pruebas de interfaz, encontré un problema fácil de pasar por alto. El comando de Jest llevaba escrita a mano la lista de ficheros. Podíamos añadir una suite nueva para un minijuego y seguir viendo el resultado en verde sin haberla ejecutado. Cambié el comando para que Jest descubriera las suites automáticamente. Con ese cambio, cualquier compañero que añadiera pruebas podía usar el mismo comando del proyecto sin tener que acordarse de editar también el listado. [Cambio en la configuración de Jest](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/36a2f93ec97a2bd26f1b3c0c8b0be6144e414c92)

#### Revisión de autorías y navegación de la memoria

Contrasté las aportaciones compartidas con los commits y el acta de UniMovil. Corregí mi ficha para distinguir mi papel como jefe de revisión y registrador del trabajo de Yong Sheng como revisor. Recogí la confirmación de las cinco fichas en el [seguimiento de las RTF](../rtf/Seguimiento.md), donde G4-L-09 y G5-15 remiten a la misma comprobación.

Con ayuda de ChatGPT, sustituí el resumen repetido de apartados por un [índice con enlaces](#indice), añadí accesos a las historias y a las cinco fichas y reuní las indicaciones comunes de los Sprint Backlogs. También agrupé las explicaciones de HU04 y UniMovil en mi apartado para conservar las evidencias sin repetir la misma descripción.

<a name="joaquin-71-balance"></a>

#### Balance de mi aportación

En conjunto, participé en definir qué se iba a entregar, convertirlo en trabajo que pudiera seguir el equipo, desarrollar una parte importante de la aplicación y dejar constancia de cómo se probó. Mi aportación al Planificador no se limita al código del motor ni a la redacción final: empezó al montar el proyecto y las historias, pasó por los incrementos de cada sprint y continuó con las revisiones y la preparación de la entrega.

[Volver al índice](#indice)

<a name="ficha2"></a>

### 7.2. Antonio Bucciarelli Imbrondone — Desarrollo, pruebas, refinamiento del Product Backlog y revisiones técnicas

#### Sprint 1

La página del Sprint 1 recoge el arranque del equipo. Mis ediciones de esa página datan del 18 de octubre, ya durante el Sprint 2.

#### Sprint 2

El 18 de octubre revisé en la wiki la documentación del primer sprint.

En el Sprint 2 me ocupé de un cambio que afectaba a toda la aplicación. Hasta entonces bastaba con enseñar una lista de To-Dos. Al introducir cuentas, había que saber a quién pertenecía cada tarea. Implementé el registro, el inicio de sesión y la gestión de la sesión en Flask. Modifiqué el esquema de datos y la API para asociar los To-Dos con su usuario. Preparé también las pantallas de registro y acceso para que ese recorrido pudiera hacerse desde el navegador. [Cuentas y API de To-Dos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/677152cfe88277dec94be61d2bd4626bb205d6b5) · [Formulario de registro](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/0b8d8baf6de9dc4238078b3ef18cafa0a4f35cda)

Al registrar una cuenta, Flask guardaba el hash de la contraseña y dejaba el identificador de usuario en la sesión. Ese mismo identificador se utilizaba al crear una tarea y al consultar la lista. Así se podía seguir un recorrido completo: registrarse, crear un pendiente, salir y recuperar la lista al volver a entrar. También distinguí dos errores que requerían mensajes diferentes en el formulario. Intentar registrarse con un correo ya utilizado devolvía un conflicto, mientras que intentar entrar con credenciales incorrectas devolvía un error de autenticación. [Implementación de ambos casos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/677152cfe88277dec94be61d2bd4626bb205d6b5)

**Primeras pruebas de autenticación y aislamiento de datos.** Junto con la implementación del registro, el inicio de sesión y la integración de los To-Dos, incorporé pruebas unitarias utilizando `unittest` y el cliente de pruebas de Flask. Comprobé el registro correcto de una cuenta, el rechazo de correos duplicados, las validaciones del formulario, el inicio de sesión con credenciales correctas e incorrectas y la protección de las rutas que requerían autenticación. También preparé pruebas para crear, consultar, modificar y eliminar tareas rápidas. Una de las comprobaciones más importantes consistió en utilizar dos clientes diferentes para verificar que las tareas creadas desde una cuenta no estuvieran disponibles para la otra.

Con estos cambios quedaron integradas las primeras funcionalidades de autenticación y gestión de tareas rápidas, sobre las que posteriormente se fueron incorporando el resto de las funcionalidades personalizadas de la aplicación.

[Integración de HU20, HU21 y HU27 y primeras pruebas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/ec77360)

En la documentación del arranque dejé indicado hasta dónde habíamos llegado. Ya estaban definidos el objetivo, el alcance y la tecnología, pero aún quedaban por verificar las pruebas y reunir las evidencias de las reuniones. El siguiente paso que anoté fue concreto: conectar las primeras vistas con la API de Flask. Esa anotación permite entender por qué la autenticación y los To-Dos aparecen juntos en el incremento siguiente.

#### Sprint 3

El 30 de octubre actualicé en la wiki la documentación del Sprint 2. [Historial del Sprint 2](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-2/_history)

Una parte concreta de esa actualización fue completar la retrospectiva. Recogí un avance que ya podíamos demostrar, la conexión entre el frontend y el backend, y también lo que nos había costado conseguirla. Habíamos calculado mal cuánto trabajo cabía en el sprint y nos costaba revisar algunos cambios generados con ayuda de IA. Dejé por escrito tres acciones para el siguiente ciclo: ajustar el alcance a la capacidad real, mantener la comunicación durante el desarrollo y entender el código antes de integrarlo. Así quedó registrado qué queríamos cambiar en nuestra forma de trabajar y de dónde venía cada propuesta.

#### Sprint 4

En el Sprint 4 desarrollé la HU12. Una asignatura podía resultar difícil y, aun así, tener menos prioridad que una entrega cercana. Por eso guardé por separado la dificultad y la prioridad de las asignaturas, y mantuve una prioridad propia para las tareas. Actualicé el formulario, la validación de la API y las pruebas. [HU12 y sus pruebas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/ae5c930e440c5a0a6ea016c053a7607f69ba33e0)

Un caso en el que me fijé fue la edición parcial. Si el estudiante cambiaba la prioridad de una asignatura, había que conservar la dificultad que había elegido anteriormente. Si enviaba un nivel inválido, la respuesta debía indicar el error y los datos guardados tenían que seguir como antes. Añadí pruebas para ambos recorridos y para el valor medio que recibe una asignatura nueva cuando el usuario todavía no ha indicado su dificultad.

Comprobé también el paso de esta información al planificador. Que la etiqueta «alta» se viera en la pantalla de asignaturas solo demostraba una parte de la historia. La prueba de integración verificaba que los valores guardados quedaran disponibles para HU06, que era donde iban a influir en el reparto. Incluí además el caso de dos cuentas para comprobar que la prioridad elegida por una persona se mantuviera dentro de sus propios datos. [Casos de edición, integración y separación por usuario](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/ae5c930e440c5a0a6ea016c053a7607f69ba33e0)

#### Sprint 5

En el Sprint 5 añadí otra decisión del estudiante mediante la HU16. Si indicaba que se concentraba mejor en una franja concreta, el planificador debía favorecer los huecos de esa franja. Implementé esa priorización y escribí pruebas tanto para la API y el motor como para el recorrido de preferencias en la interfaz. [Prioridad de los huecos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f8981dc929d481a325e89547035162e18dbaa673) · [Pruebas de API](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/37ec89651bf34849b24bec80f4d8bd8b98efb638) · [Prueba del formulario](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/69fb4e619adaa58f96202183f76062c805bf3305)

**Qué ocurre cuando un hueco abarca dos franjas.** Al llevar las preferencias al motor apareció un caso que el formulario por sí solo no resolvía. Si alguien prefería estudiar por la tarde y tenía libre de 13:00 a 16:00, parte de ese hueco pertenecía a la mañana. Separé el tramo a partir de las 14:00 para que el motor pudiera aprovechar primero las dos horas de tarde y conservar el resto del hueco para el reparto cuando correspondiera. Para quien no eligiera franja dejé el orden cronológico. Las sesiones asignadas se volvían a ordenar por hora al mostrarse. [División de huecos y orden de las sesiones](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f8981dc929d481a325e89547035162e18dbaa673)

**Del formulario al horario.** Probé por separado qué recibía una cuenta sin preferencias guardadas, qué ocurría al actualizar una elección anterior y qué recuperaba el generador al volver a entrar. En el navegador comprobé que la franja seleccionada viajara con la petición de generar el plan. En la API cubrí duraciones inferiores a 15 minutos, superiores a 240 y entradas como decimales o texto. Así pudimos distinguir un fallo al guardar la preferencia de otro que solo apareciera al generar la semana. [Casos de la API](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/37ec89651bf34849b24bec80f4d8bd8b98efb638) · [Recorrido de preferencias en Jest](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/69fb4e619adaa58f96202183f76062c805bf3305)

**Revisión y refinamiento del Product Backlog.** Durante la última parte del sprint dediqué una parte importante de mi trabajo a revisar las historias de usuario que habíamos ido incorporando al proyecto. Al leerlas conjuntamente encontré diferencias en la terminología, funcionalidades que aparecían descritas en varias historias y criterios de aceptación que necesitaban concretarse para poder comprobarlos.

Empecé por establecer definiciones comunes para conceptos como las sesiones de estudio, las tareas, las entregas y los exámenes. Después revisé las historias individualmente, ajustando su descripción, sus criterios de aceptación y la relación que mantenían con otras funcionalidades del sistema. También participé en la incorporación y revisión de las historias que ampliaron el catálogo hasta HU48.

Una de las decisiones que tomé durante este proceso fue integrar el registro de exámenes de HU03 dentro de HU04. También revisé la relación entre la generación automática del horario y su visualización, así como las historias relacionadas con el seguimiento del estudio. En el caso de los To-Dos, incorporé el filtrado y la búsqueda de HU28 y HU29 como criterios de aceptación de HU27, evitando mantener estimaciones independientes para funcionalidades que formaban parte de la misma lista.

Reflejé estas decisiones en el análisis INVEST y revisé las evidencias asociadas a las historias para que pudiera distinguirse qué funcionalidades estaban desarrolladas, cuáles seguían pendientes y cuáles habían quedado integradas en otras historias.

[Definiciones comunes](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/e6f62f7) · [Consolidación de HU03](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/dff440d) · [Incorporación de HU48](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/9ef3397) · [Revisión de criterios y evidencias](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c281f6c)

**Revisiones técnicas formales.** Participé junto con Pablo Hernández y Andrés Fernández en la revisión técnica formal del proyecto Buscador de Sombras. Revisamos la documentación de la wiki y el código disponible en el repositorio, contrastando las historias de usuario y sus criterios de aceptación con las funcionalidades desarrolladas. También examinamos la documentación de los sprints y el seguimiento de riesgos para identificar aquellos aspectos que necesitaban evidencias adicionales.

En cuanto a las revisiones que recibimos sobre nuestro propio proyecto, participé en la preparación y actualización de las actas de los grupos 4 y 5 y en la elaboración de la guía de correcciones correspondiente al Grupo 5. Este trabajo permitió organizar las observaciones recibidas y dejar documentada la respuesta del equipo ante los problemas señalados.

[Guía de correcciones del Grupo 5](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/fa52c41) · [Documentación del Grupo 4](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/47c7d6e) · [Actualización del acta del Grupo 5](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/3b8ae8a)

**Qué versión se enseñó en cada sprint.** Para el seguimiento de la RTF reconstruí una tabla con las fechas de cierre, el commit de referencia y los cambios incorporados en los cuatro primeros sprints. Anoté aparte las ediciones de la wiki y las issues abiertas en cada periodo. El 30 de noviembre el quinto incremento seguía en curso, así que identifiqué su referencia como provisional. Esto permitía que otro integrante localizara, por ejemplo, la versión disponible al cerrar el Sprint 4 sin confundirla con las correcciones que entraron después. [Reconstrucción de las líneas base](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/187e0a9c689100af8895b81fa450a506bc0142bd)

#### Sprint Final

Después de las revisiones externas volví sobre los estados de las historias y documenté por qué algunas funcionalidades quedaban dentro del alcance final. También dejé por escrito el motivo de la duración del Sprint 2, que se perdía si solo se miraban las fechas de inicio y cierre. [Decisiones de alcance](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/73873c5eeabcd8550d635eb3781c7f62be859470) · [Duración del Sprint 2](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/80b2934b5956bc4c058fe4b3af25056d1dad130b)

Para el hallazgo G5-04 preparé una verificación del borrado de asignaturas sobre una copia de SQLite de la versión revisada. Esto permitía repetir el caso con datos de esa versión y conservar el original. Documenté el comportamiento con y sin exámenes y enlacé el resultado desde la historia, la documentación de la API y el seguimiento de la RTF. [Verificación de G5-04 y documentación de HU01](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/3e3bc408fbd407ebf5e3aa3a052d767f59a94e85)

Para que la comprobación de G5-04 se pudiera interpretar sin leer todo el código, preparé dos asignaturas con datos distintos. Historia tenía una tarea y una entrega. Biología tenía además un examen. Primero intentaba borrar Biología y comprobaba que la API devolviera 409 y que las dos tablas siguieran exactamente como estaban. Después borraba Historia y verificaba que la tarea y la entrega siguieran existiendo, ya sin asignatura. Por último comprobaba las referencias de SQLite. De ese modo el resultado cubría tanto la respuesta visible como el estado en el que quedaban los datos. [Datos y comprobaciones del ensayo](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/3e3bc408fbd407ebf5e3aa3a052d767f59a94e85)

Otro punto de la revisión afectaba a cómo describíamos la independencia de HU06. La ficha enumeraba varias relaciones con otras historias, pero en INVEST aparecía como independiente. Revisé qué datos hacían falta para que el motor produjera sesiones y qué opciones solo modificaban el resultado cuando estaban configuradas. También precisé cómo influía un examen próximo: adelanta la preparación de la asignatura, aunque el examen no aporte minutos propios al reparto. Dejé vinculadas la descripción, los criterios de aceptación y las pruebas que ejercitan ese comportamiento. [Revisión de HU06 e INVEST](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/6df929aee5efab8059d3c97ec7aa38ef9dc6b5d9)

**Dos historias con decisiones de cierre distintas.** Al actualizar las fichas de HU41 y HU46 dejé constancia de la versión y los tamaños de pantalla revisados en Chromium. En HU41 los módulos cabían sin solaparse en móvil, tableta y escritorio, pero había un detalle a 768 píxeles: las métricas aparecían en tres columnas y el criterio de aceptación pedía dos. Registré el ancho exacto y lo que faltaba repetir, y la historia quedó en revisión. Para HU46, el juego 2048, documenté qué se había comprobado con teclado y controles táctiles, además de la fusión de fichas, el reinicio, la persistencia y el récord. En ese caso las evidencias sí permitían reflejar el cierre en la ficha y en el tablero. [Comprobaciones y estado de ambas historias](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/7fe09af)

Al justificar el alcance final expliqué también por qué editar sesiones, marcarlas como completadas y replanificar las pendientes seguían abiertas. Las tres dependen de qué información conservamos de una semana a la siguiente. Editar una sesión presupone que podemos recuperar esa sesión concreta; replanificar presupone, además, que sabemos cuáles siguen pendientes. Dejé esa relación escrita junto a la decisión del equipo sobre las funciones que ya estaban integradas. Es una valoración hecha durante el cierre, y así quedó fechada en el documento. [Decisión de alcance de la entrega](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/73873c5)

**Corrección de la distribución del panel principal (HU41).** En una primera comprobación detecté que, a 768 píxeles de anchura, las métricas del panel principal se distribuían en tres columnas cuando el criterio de aceptación establecía dos. Por este motivo mantuve la historia en revisión hasta resolver la diferencia.

El 14 de diciembre modifiqué las reglas de distribución de las métricas y actualicé las pruebas correspondientes. Comprobé el resultado en Chromium utilizando los modos claro y oscuro, con anchuras de 375, 430, 768, 1366 y 1920 píxeles. La distribución final mostraba una, dos o cuatro columnas según el espacio disponible, sin solapamientos ni desbordamientos horizontales. Una vez comprobado el resultado, actualicé el estado de la historia y sus evidencias.

**Finalización de la búsqueda y el filtrado de To-Dos (HU27).** Durante la revisión final de las historias comprobé que la búsqueda por título, que habíamos incorporado documentalmente a HU27, todavía necesitaba completarse en la aplicación. Implementé la búsqueda parcial sin distinguir entre mayúsculas y minúsculas y permití combinarla con los filtros de tareas pendientes y completadas.

Añadí pruebas en Jest para comprobar situaciones concretas. Por ejemplo, si el usuario seleccionaba las tareas completadas y después realizaba una búsqueda, al borrar el texto debía seguir viendo únicamente las tareas completadas. También comprobé que apareciera un mensaje cuando no hubiese coincidencias y que desapareciera al introducir una búsqueda válida. Otra comprobación consistió en verificar que estas operaciones de filtrado no generaran peticiones innecesarias al servidor.

Tras incorporar los cambios de HU27 y HU41, la ejecución conjunta de las pruebas registró 219 pruebas de Python y 171 de Jest superadas.

[Implementación y pruebas de HU27 y HU41](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/dbb464c)

**Revisión definitiva del alcance y las historias de usuario.** Durante el cierre del proyecto volví a contrastar las 48 historias de usuario con las issues de GitHub, el Product Backlog, la documentación técnica y la memoria final. Revisé las descripciones y los estados de las historias, actualicé las evidencias disponibles y documenté las razones por las que determinadas funcionalidades habían quedado fuera de la entrega.

El resultado de esta revisión permitió distinguir 21 historias terminadas, 9 absorbidas y 18 abiertas. Entre otras decisiones, aclaré la situación de HU02, ya que disponer de una franja horaria general no equivalía a permitir que el usuario configurase una disponibilidad diferente para cada día de la semana.

También actualicé el análisis INVEST para que recogiera las últimas modificaciones del catálogo. Revisé las dependencias funcionales, las incertidumbres relacionadas con la estimación y las historias que necesitaban dividirse antes de abordarse en futuros sprints. Finalmente, incorporé a la memoria el apartado 2.2.1 con los resultados de la evaluación y un enlace al análisis completo.

[Revisión de las 48 historias](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/94f0192) · [Actualización de INVEST](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/605d320) · [Incorporación a la memoria](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/d005d30)

**Seguimiento de las correcciones y requisitos de calidad.** En la última revisión de los hallazgos de los grupos 4 y 5 contrasté las observaciones que seguían pendientes con las modificaciones incorporadas al repositorio. Revisé la correspondencia entre las cifras de pruebas, la documentación de las historias entregadas y las evidencias disponibles en la Wiki y en la memoria.

Para responder a la observación sobre los requisitos no funcionales, incorporé seis criterios medibles relacionados con la privacidad, la seguridad de las contraseñas, la persistencia, la validación de entradas, la usabilidad y la mantenibilidad. Para cada uno indiqué la condición que debía cumplirse y la forma de comprobarla.

También aclaré la denominación de StudyPlan, documenté la personalización del avatar como una mejora adicional y amplié la explicación sobre el seguimiento de riesgos y la interpretación de las contribuciones individuales. Finalmente, actualicé el registro de las RTF, diferenciando los hallazgos que ya disponían de evidencia suficiente de aquellos que todavía requerían una comprobación o confirmación del equipo.

[Actualización de los requisitos y seguimiento de las RTF](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/361c757)

[Volver al índice](#indice)

<a name="ficha3"></a>

### 7.3. Yong Sheng Zhou Zhou — Scrum Master y desarrollo

#### Sprint 1

Dentro del primer Sprint en el cual se desarrollaron las Historias de Usuario y se inició el trabajo en GitHub, ayudé en la elaboración de las historias de usuario que redactamos inicialmente para el proyecto.

#### Sprint 2

En octubre actualicé la página del Sprint 2 y creé en la wiki la página de gestión del riesgo. [Historial del Sprint 2](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-2/_history)

Al preparar la página del sprint dejé identificadas las historias seleccionadas, entre ellas registro, inicio de sesión, asignaturas y lista rápida de To-Dos. Actualicé la descripción de HU23 en esa página conforme evolucionaba el backlog. Conservar la redacción de cada revisión permite seguir lo que entendíamos por la historia en ese momento y contrastarlo con el apartado individual de asignatura que se materializó después.

En la wiki también empecé a recoger situaciones que podían afectar al trabajo del grupo. Estimar con poca experiencia, perder disponibilidad en semanas de parciales o tener dificultades con el cambio de tecnología tenían consecuencias distintas para un sprint. Registrar esas diferencias nos daba una referencia al planificar: reducir el número de historias podía ayudar frente a una semana corta, mientras que una dificultad con Flask requería reservar tiempo para entender la integración. [Gestión del riesgo en la wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Gestión-del-riesgo)

#### Sprint 3

Abrí la página del Sprint 3 y actualicé la del Sprint 1.

En el Sprint 3 implementé la gestión de asignaturas y su apartado individual. Además de crear, editar y borrar, comprobé los límites entre cuentas. Si un usuario pedía por su identificador una asignatura de otra persona, la API debía responder igual que ante una asignatura inexistente. Documenté ese contrato y añadí pruebas para la autenticación, las entradas vacías y las operaciones sobre una asignatura concreta. Incorporé también pruebas de interfaz con Jest. [API y aislamiento entre cuentas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f25fad8ba4328dfcfccb95b6efd3254a694eb84f) · [Primeras pruebas con Jest](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/1b70c3e70707abf611d6da0958c04bb781570375)

En las asignaturas, una misma operación se podía comportar de manera distinta según quién la hiciera. Por ejemplo, al editar un nombre con espacios alrededor se podía normalizar el texto antes de guardarlo. En cambio, un nombre que quedara vacío tenía que rechazarse. Al escribir el contrato de la API dejé ejemplos de los códigos de respuesta y expliqué qué campos podía esperar el frontend al abrir el detalle. Eso servía al equipo para reproducir un problema con una petición concreta sin tener que repetir todo el recorrido de la interfaz. [Contrato documentado y pruebas de asignaturas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f25fad8ba4328dfcfccb95b6efd3254a694eb84f)

También trabajé en que las pruebas pudieran seguir usándose después de integrar cambios de varias personas. Reuní los casos de backend tras la integración de ramas y conservé sus comentarios. Para el frontend incorporé la configuración de Jest, una suite para la aplicación y las instrucciones de ejecución en el README de pruebas. Dejé separado qué podía comprobar el cliente de Flask y qué necesitaba ejecutar el JavaScript de la página. [Integración de las pruebas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/89e624c54d3d8e54388de4252588aa8300d61c1c) · [Suite e instrucciones de Jest](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/1b70c3e70707abf611d6da0958c04bb781570375)

Finalmente, documenté el desarrollo del sprint en la wiki del GitHub incluyendo el goal, planning, review y retrospective.

#### Sprint 4

En el Sprint 4 amplié el apartado con el temario y corregí un detalle al editarlo: al borrar líneas vacías, la limpieza tenía que conservarse después de guardar y volver a abrir. [Gestión del temario](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f5dcd8d10b8d15c439b00c4dc0c5a9c272f40169) · [Corrección del guardado](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/12d7c69222c994f2a34c091555ba1e0ec1ffb9ca)

En la HU26 distinguí el título del tema de los apuntes que escribía el estudiante. Al título le venía bien quitarle los espacios sobrantes. En unos apuntes de varias líneas, en cambio, los saltos podían ser parte de la estructura que el usuario quería conservar. Preparé un caso de prueba para guardar y recuperar ese texto. Añadí otros para filtrar los temas pendientes y para editar un campo sin sobrescribir los demás.

El borrado también tenía dos alcances. Eliminar un tema debía conservar el resto del temario de la asignatura. Eliminar la asignatura sí debía retirar sus temas. Probé las dos operaciones y el intento de editar o borrar un tema de otra cuenta. El fallo de las líneas vacías que corregí después tenía otro origen: importaba el resultado de guardar una edición y volver a abrirla, porque mientras el editor seguía en pantalla parecía que el cambio ya se había aplicado. [Implementación y pruebas del temario](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f5dcd8d10b8d15c439b00c4dc0c5a9c272f40169) · [Persistencia de la edición](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/12d7c69222c994f2a34c091555ba1e0ec1ffb9ca)

#### Sprint 5

En el Sprint 5 corregí la vista que mezclaba horas ocupadas y sesiones de estudio. La prueba anterior solo comprobaba el orden de las sesiones, por lo que podía pasar aunque una clase apareciera fuera de lugar. Amplié la comprobación al conjunto. También añadí la visualización de los descansos entre sesiones consecutivas y pruebas específicas para ese caso. En paralelo corregí un fallo al añadir tareas y entregas para que llegaran al plan de estudio. [Orden cronológico y prueba](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/e3dde03e86ca3cdb007df9f01dcd8a17413e7830) · [Descansos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/da73f33c128e7f81a01ed1a0076a28adf1ddd714) · [Pruebas de descansos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f055f102c1a826d9fe908be78c7cf70ac50f037b) · [Tareas y entregas en el plan](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c3de7ba09a8df2c6f420d56d17ce5b31dfd9ac41)

Participé como revisor en la [RTF documental de UniMovil](#rtf-documental-de-unimovil) junto a Joaquín.

Para los descansos preparé dos horarios pequeños cuyo resultado debía ser distinto. En uno había dos sesiones consecutivas y la pantalla tenía que enseñar el descanso con su etiqueta y sus horas. En el otro aparecía un bloqueo después de la primera sesión. Si el usuario había indicado que estaba ocupado, pintar ese intervalo como descanso daba una explicación equivocada de su día. Dejé los dos ejemplos en la suite para que un cambio en el calendario se pudiera comprobar sin revisar una semana entera a mano. [Los dos horarios de prueba](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f055f102c1a826d9fe908be78c7cf70ac50f037b)

También revisé el plan desde la pantalla en la que empieza a usarlo el estudiante. Corregí el alta de tareas y entregas y su incorporación a la generación semanal. En otras vistas encontré que algunos elementos perdían contraste al cambiar al tema oscuro. Ajusté asignaturas y horario, añadí una prueba de regresión y corregí después el caso de los recordatorios. Son cambios pequeños por separado, pero afectan a cosas que el estudiante consulta de un vistazo: qué tiene pendiente, a qué hora está ocupado y qué aviso debe atender. [Actividades del plan](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c3de7ba09a8df2c6f420d56d17ce5b31dfd9ac41) · [Contraste en asignaturas y horario](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/2b7f1dafb22bb58af1f2bf28e64eec83b8c278f4) · [Recordatorios en modo oscuro](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f1ef8da6f0bff25276b1e01475e9ef1036e98545)

**Comprobaciones durante la revisión de UniMovil.** En la reunión del 30 de noviembre, Joaquín llevó el registro y yo participé como revisor. Uno de los casos que contrastamos fue el de un gestor que abría un aviso A y enseguida seleccionaba otro B. Si la primera respuesta llegaba tarde, el formulario podía conservar los datos de A mientras la lista ya señalaba B. El grupo revisado aportó una prueba que invertía deliberadamente el orden de las respuestas. Ese ejemplo permitía verificar el problema con dos avisos concretos y comprobar sobre cuál se ejecutaba la acción.

Otro caso cuyo seguimiento revisamos fue la baja de una cuenta. Si fallaba el proveedor de identidad, la cuenta podía seguir activa después de haber perdido sus adjuntos. Durante la revisión se distinguieron el fallo inicial y el reintento posterior, porque los archivos debían conservarse en el primero y eliminarse al completarse la baja. El acta recoge la respuesta del equipo de UniMovil y las pruebas de regresión que aportó. Mi participación fue revisar ese comportamiento y su evidencia junto al grupo.

Finalmente, estuve a cargo de la redacción de la documentación relacionada a este Sprint, recopilándola dentro de su respectivo apartado de "Sprint 5" en la wiki del GitHub.

#### Sprint Final

En nuestro propio producto corregí el aislamiento de la base de pruebas y revisé qué ocurría cuando se intentaba eliminar una asignatura que tenía tareas, entregas o exámenes asociados. Eran problemas distintos: uno afectaba a la fiabilidad de las comprobaciones del equipo y el otro a los datos que encontraba el estudiante al usar la aplicación. [Aislamiento de las pruebas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f45cf9d2ea0b31df62c20c3cb88b37e97b1fb8c0) · [Borrado con datos asociados](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/646749ac7d739d33050eae15139cef1d042be4d5)

Como Scrum Master trabajé en que se pudiera reconstruir qué habíamos previsto, qué se había enseñado y qué acordábamos cambiar después. Mantuve páginas de sprint en la wiki y, para la entrega, reuní los plannings, las reviews y las retrospectivas de los cinco primeros sprints. Al reunir los backlogs con sus documentos y trasladar la reflexión sobre estimaciones a la memoria, quedó más fácil comparar el plan inicial con lo que el equipo acabó entregando. También ayudé a redactar la memoria final, trasladando contenido que ya teníamos en la wiki de GitHub y reorganizando algunas secciones para que la información quedara mejor estructurada. [Plannings](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/a6a6c8b1192d3b1f925cb6973b0a341fdd47de42) · [Reviews](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/596e7627aac32ce7ea9020c9acacc25afcc15227) · [Retrospectivas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/1f6be7d16fc752a5ce079bfd66b40ab709701c64) · [Reflexión sobre estimaciones](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c1a41498cfb468b241c6196bd974191ffd860404)

**Ejecutar pruebas sin tocar la base de la aplicación.** Preparé un punto de entrada que crea un directorio temporal, configura allí la base de SQLite y después descubre las pruebas de Python. Añadí una comprobación antes de ejecutarlas: la ruta que resuelve el backend tiene que coincidir con la base temporal que acaba de crearse. Si apuntan a sitios distintos, la ejecución se detiene y explica el motivo. El detalle del orden importa porque descubrir los módulos de prueba ya puede cargar partes de la aplicación. Documenté el procedimiento para que el siguiente integrante pudiera repetirlo desde su copia del proyecto. [Ejecutor y documentación de pruebas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f45cf9d2ea0b31df62c20c3cb88b37e97b1fb8c0)

**Conservar los datos cuando falla una operación.** Para el borrado de asignaturas incluí un caso en el que falla la operación después de haber empezado. La prueba comprueba que las actividades y la asignatura quedan como estaban al principio. Añadí casos para las actividades de otra cuenta y para el conflicto que se produce si queda un examen asociado. También corregí un problema independiente en el acceso: si alguien elige una contraseña con espacios, el registro y el inicio de sesión tienen que respetar exactamente la misma cadena. Dejé una prueba que recorre ambos pasos. [Borrado y conservación de datos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/646749ac7d739d33050eae15139cef1d042be4d5) · [Registro y acceso con espacios](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/5b1e502490cfadffbcd8b041773313968e1f96ac)

**Completar el expediente de la RTF del Grupo 5.** Durante el cierre contrasté el informe original con el acta y la guía de correcciones. Añadí el PDF al índice de RTF y al README del proyecto, y amplié el apartado 3.2 de esta memoria con la versión revisada (`4e14f3a`), los 31 hallazgos y la recomendación de rechazar esa versión y repetir una revisión breve de los problemas críticos e importantes. También dejé indicado que el acta posterior del 30/11 sigue en borrador, sin firmas ni ratificación. [Informe original del Grupo 5](../rtf/Informe_RTF_Planificador_de_Estudios_Grupo-5.pdf) · [Índice de RTF](../rtf/README.md) · [Seguimiento de hallazgos](../rtf/Seguimiento.md)

**Qué nos llevamos de las estimaciones.** Al redactar la reflexión final expliqué por qué una historia que parecía pequeña podía crecer al conectarla con el resto del producto. En el planificador, por ejemplo, además de desarrollar el reparto había que tener en cuenta de dónde venían las actividades y cómo probar el horario resultante. La propuesta que dejé para un proyecto posterior fue refinar primero la historia, desglosar análisis, diseño, implementación, pruebas e integración, y registrar con una misma unidad el esfuerzo previsto y el real. Así una retrospectiva posterior tendría dos cifras comparables y podría explicar en qué parte apareció la desviación. [Reflexión incorporada a la memoria](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c1a41498cfb468b241c6196bd974191ffd860404)

[Volver al índice](#indice)

<a name="ficha4"></a>

### 7.4. Andrés Fernández Cordero — Desarrollo, backlog y trazabilidad

#### Sprints 1 a 3

En estos sprints participé en las reuniones del equipo y di mi opinión sobre la organización de los sprints y sobre las historias de usuario que definimos al principio. También estuve en contacto con mis compañeros por WhatsApp para avisarles de los errores que me iba encontrando. Es un trabajo que no dejó rastro en GitHub: mis primeros commits son del Sprint 4, con los recordatorios.

#### Sprint 4

En el Sprint 4 implementé la primera versión de los recordatorios de la HU19. Añadí una ruta en Flask que reúne las entregas y los exámenes de los siete días siguientes, los ordena por cercanía y les asigna una urgencia, y un panel en Inicio que los muestra. Lo acompañé de dos pruebas: una sin sesión iniciada, que debe dar un 401, y otra con un usuario identificado. Al subirlo se me coló una copia entera del proyecto dentro de una subcarpeta, y la quité en el commit siguiente, que es el que contiene el código de la historia. Más tarde Joaquín hizo configurable la antelación de los avisos. [Implementación de HU19 y limpieza](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c4206065f4e69c0674bc935dbb0a253c60a95b6d)

#### Sprint 5

En el Sprint 5 preparé un índice único para localizar las historias del backlog. Marqué duplicados y enlacé HU45, HU46 y HU47 con sus issues, de forma que quien revisara una historia pudiera continuar hasta su seguimiento. También preparé un recorrido de pruebas para la revisión técnica y participé con Antonio y Pablo en la revisión de Buscador de Sombras. [Índice del backlog](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/9ee50011039df405ba95e449fb87c715ee7b0a0a) · [Duplicados](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/51bca20ab5fc11b16950168651b4facb139ac608) · [Historias e issues](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/397f01fbca7d16c72bcf3b8dae94ae747e4e16b5) · [Recorrido de revisión](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/95cf791b0d8f4bdcb4d7e42b3bd5d73e8d290e85)

Al hacer el índice vi que los títulos de algunas issues no coincidían con las fichas y que los tres minijuegos nuevos no tenían issue. Ajusté los títulos de [#14](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/14), [#20](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/20), [#54](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/54) y [#55](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/55) y abrí [#56](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/56), [#57](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/57) y [#58](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/58) para Sudoku, 2048 y Simon. Esas issues solo dejan registrado el trabajo: los juegos los programó Joaquín. También puse al día el README con lo hecho hasta el Sprint 4. [README](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/a7326c55be087217bb0bf271633f6a7aeee567f6)

#### Sprint Final

Empecé este sprint por las RTF que nos habían hecho los grupos 4 y 5. Preparé un registro con todos los hallazgos, la respuesta del equipo y el estado de cada uno, y fui resolviendo los que podía corregir yo: riesgos que no coincidían entre documentos, el análisis INVEST de la HU06 y textos de Inicio y de los manuales que prometían cosas que la aplicación no hacía. Cerré además las issues [#34](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/34) y [#35](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/35) tras comprobar que las pruebas cubrían los dos errores. [Registro de seguimiento](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/3969350bc651696a11c47c629e56d39fd765da96) · [Riesgos e INVEST](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/00d7d895b78782d1e5e6321f7245171db0cedb0e) · [Inicio y manuales](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c27d6500ea80e1aa21070679d7928e6babea5dd5)

Al contrastar lo que se veía en pantalla con los criterios de aceptación, corregí un dato que faltaba: el aviso debía mostrar la asignatura. Con varias actividades próximas, ese dato permitía identificar a qué materia correspondía cada aviso. [Corrección del criterio CA02](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/eb3ecc78f3b8eec10ddc8514b41a14df56b13709)

En el Sprint Final reuní los resultados de pruebas en una tabla y documenté la relación entre historias y pruebas. Corregí enlaces a la wiki y trabajé en las reflexiones de la memoria sobre cómo evolucionó la forma de planificar. También apliqué una corrección en Flask para leer la clave de sesión del entorno y dejar el modo de depuración desactivado por defecto. [Resultados y trazabilidad](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/2427691d9b12cce9ac38e36b5caa7713701e5ae8) · [Reflexión sobre la planificación](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f7e44e605954549d42d44d94c529c47f60f97c9a) · [Configuración de Flask](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/74b808c43d35c7dc5fa647c4cd69a15c0db570ec)

En la memoria reuní en un solo documento los apartados 2.1 a 2.5 y 2.7 a partir de lo que ya teníamos escrito entre todos, y redacté las reflexiones del 2.3 y el 2.4 sobre cómo cambiaron los resultados y nuestra forma de trabajar. Del 2.5 escribí un primer texto que Joaquín amplió después. [Apartados reunidos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/df749ea8acfc6387e94cd08de1cbd7ad17eec824) · [Reflexión del 2.3](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/036fbcdf25b82d012bc214205a5a7fb1ae487e49) · [Reflexión del 2.4](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/75e43b0c7bb8f67dfa29519efbf5aee2723a7b02)

[Volver al índice](#indice)

<a name="ficha5"></a>

### 7.5. Pablo Hernández Roldán — Horario de clases, usabilidad y modularización del backend

#### Sprint 1

En el arranque del proyecto participé en las reuniones iniciales del equipo para definir el enfoque y el alcance de StudyPlan. Colaboré en la toma de decisiones en grupo sobre cómo abordar la aplicación y en la discusión de las primeras historias de usuario para acotar qué funcionalidades eran prioritarias y cómo debían organizarse. Al tratarse de un trabajo inicial de diseño y coordinación en grupo, esta fase no dejó entregas individuales registradas bajo mi cuenta en el historial de GitHub.

#### Sprint 2

Durante este sprint me encargué de probar el funcionamiento inicial de la aplicación y de actualizar directamente la wiki del proyecto con capturas de pantalla para apoyar la presentación en clase, de modo que quedara constancia visual del avance real del producto. También creé y actualicé el pie de página de la wiki para unificar la navegación entre apartados. [Pie de página de la wiki del 19 de octubre](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/_Footer/33684c178ef4ec5f14c69f8b469e3fb56fbe7cce)

Además, añadí comentarios al código existente para mejorar su legibilidad y facilitar que todos los integrantes del grupo entendiéramos el flujo entre las primeras vistas y el servidor antes de seguir ampliando funcionalidades.

#### Sprint 3

En el Sprint 3 colaboré presencialmente en clase junto con otros miembros del grupo para poner al día la documentación pendiente en la wiki, centrándonos especialmente en completar la información que había faltado del Sprint 2 (planning, review y retrospectiva). Al trabajar de forma conjunta desde un mismo portátil, las actualizaciones quedaron subidas desde la cuenta del compañero que llevaba el equipo en ese momento, por lo que no figuran commits ni ediciones individuales bajo mi usuario en este sprint.

#### Sprint 4

En el Sprint 4 implementé y probé la gestión del horario de clases (`HU05`) y los periodos festivos o no lectivos, conectándola con la pestaña de asignaturas. El motivo principal fue dotar al estudiante de un calendario lectivo fijo donde indicar sus clases semanales y sus días libres o vacaciones, información indispensable para que el futuro planificador automático pudiera descontar las horas ya ocupadas.

- **Backend, validaciones y conexión con asignaturas:** En `app.py` definí las tablas `horarios_clases` y `periodos_libres` en SQLite y desarrollé los endpoints CRUD `/api/horarios` y `/api/periodos-libres` con aislamiento por usuario, validación de intervalos (`hora_inicio < hora_fin`, `fecha_inicio <= fecha_fin`) y prevención de solapamientos dentro del mismo día. Para integrarlo con la pestaña de asignaturas, permití asociar cada clase tanto por `asignatura_id` como por `asignatura_nombre`, de forma que si el usuario introduce una materia nueva desde el horario se crea automáticamente en `asignaturas` con dificultad y prioridad `media` por defecto. También dejé implementadas las funciones `obtener_intervalos_ocupados` e `is_time_slot_available` para que el motor semanal pudiera consultar la disponibilidad real.
- **Interfaz, documentación y pruebas:** Desarrollé la cuadrícula semanal y la gestión de periodos festivos en el frontend (`static/horario.js`, `static/app.js`, `static/style.css` y `templates/index.html`) y comenté el código para mantener su legibilidad. Además, actualicé la documentación técnica en [base de datos](../tecnica/03-Base-de-datos.md) y [API](../tecnica/04-API.md) y añadí una batería de pruebas unitarias y de integración en [`tests/test_horarios.py`](../../tests/test_horarios.py) que cubre las operaciones CRUD, el alta automática de asignaturas, las validaciones horarias, los solapamientos, el aislamiento entre cuentas y las funciones de disponibilidad. [Horario de clases y festivos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/bf8af39a954acca71c25ebf6f1a7f66e44785265)

#### Sprint 5

En el Sprint 5 me centré en mejoras de experiencia de uso (*quality of life*), personalización, legibilidad del código y en la revisión técnica formal de otro grupo:

- **Personalización y accesibilidad visual del horario con colores:** Para facilitar la lectura rápida de la cuadrícula semanal y mejorar la accesibilidad visual sin depender únicamente del texto, incorporé una paleta de diez colores predefinidos (`COLORES_ASIGNATURA`), añadí la columna `color` en `asignaturas` con su migración en SQLite e integré el selector correspondiente al crear y editar asignaturas. El horario aplica el color elegido por el estudiante y mantiene la asignación determinista automática cuando no se selecciona ninguno, ajustando además la prueba de edición en [`tests/editar-asignaturas.test.js`](../../tests/editar-asignaturas.test.js). [Color en asignaturas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/a0e164b1c10e4cc62ec11cb3ee2bc51384672677) · [Ajuste de color en pruebas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/4af20f0719176c70db8c78cac516fd99bd6f2cc8)
- **Visualización de contraseña en inicio de sesión y registro:** Para evitar errores tipográficos al introducir la contraseña (especialmente al confirmarla en el registro) sin comprometer la privacidad dejándola visible de forma permanente, añadí en `templates/login.html`, `templates/registro.html` y `static/style.css` un botón que revela el texto únicamente mientras se mantiene pulsado. También dejé maquetado en el acceso el enlace visual de «¿Has olvidado tu contraseña?» como reserva de interfaz para una futura ampliación, enlace que posteriormente Joaquín retiró en el cierre para evitar confusiones sobre el alcance implementado. [Mostrar contraseña en login](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/d66cd03c96eb36ba416c6dbea1d6f2a66de8766d) · [Mostrar contraseña en registro](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/ff743dc9dc23fe163e3a36069e832b1220016e91) · [Enlace reservado de recuperación](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/a39c21c244dcc0e8c55d66cca4bc80feea5689bb)
- **Récords en los minijuegos:** Añadí el guardado y la visualización del mejor tiempo de Sudoku y de la puntuación máxima de 2048 en el navegador, separados por cuenta. En Simon, el récord de rondas ya se guardaba antes de mi cambio: mi aportación fue mostrarlo en la tarjeta del juego y actualizarlo al completar una ronda. Después añadí una animación visual al superar un récord. [Guardado y visualización de los récords](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/3b2656786fd0af5570718e9cb86a58ca33c72b0f) · [Animación al batir récord](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/1c60c7364938de331a05a2bb0cbc6bda926e1229)
- **Comentarios, formato y erratas:** Revisé distintos módulos de backend y frontend (`app.py`, `planificador.py` y los archivos de `static/`) para unificar el formato del código y añadir comentarios descriptivos en funciones clave que facilitaran su mantenimiento, además de corregir erratas en `README.md`. [Comentado de funciones](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/b0e15c8a4037ad27b7af41b9b460ea42d87cf24f) · [Formato en el código](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/9fd5332ab0a2df583f9921f14ee4820d3f033b33) · [Corrección de erratas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/3e8e6c84b0be98fabb833068ef8b0a9576a2f5ce)
- **Revisión técnica formal de *Buscador de Sombras*:** El 27 de noviembre participé junto con Antonio Bucciarelli y Andrés Fernández en la RTF del proyecto *Buscador de Sombras*, encargándome específicamente de revisar la parte del código del repositorio para contrastar lo implementado con sus historias de usuario y criterios de aceptación. [Informe de la RTF](../rtf/Informe_RTF_Buscador_de_Sombras.pdf)

#### Sprint Final

Mi intervención técnica principal en el Sprint Final fue resolver el hallazgo `G4-M-05` (relacionado también con `G5-25`) de las revisiones técnicas formales, mejorando la organización y la modularidad del backend.

- **Modularización del backend (`M-05`):** Hasta ese momento, prácticamente toda la lógica del servidor y las rutas de Flask se concentraban en un único archivo `app.py` de más de 2.300 líneas, lo que dificultaba localizar cada funcionalidad y realizar cambios aislados. Reestructuré el backend creando el paquete `backend/` con separación por responsabilidades: capa de acceso a datos y migraciones (`backend/db.py`), utilidades comunes (`backend/utils.py`) y Blueprints independientes por dominio (`auth.py`, `todos.py`, `asignaturas.py`, `horarios.py`, `tareas.py`, `planificacion.py`, `recordatorios.py` y `juegos.py`). De este modo, `app.py` pasó a actuar como punto de entrada ligero encargado de configurar las sesiones, registrar los blueprints y reexportar los símbolos compartidos.
- **Limpieza y adaptación de pruebas:** En la misma reestructuración eliminé la consulta obsoleta que permanecía en recordatorios, adapté `planificador.py` a la nueva organización y actualicé las pruebas afectadas: en [`tests/test_app.py`](../../tests/test_app.py) aislé `TestHU19Recordatorios` con una base de datos temporal y `usuario_id`, y en [`tests/test_configuracion_recordatorios.py`](../../tests/test_configuracion_recordatorios.py) añadí comprobaciones para verificar que los avisos de tareas y exámenes no se duplican y quedan aislados entre cuentas. [Resolución de M-05 y modularización del backend](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/6b0a96d73e3100d83e1570ee97f3a22d477a63c8) · [Seguimiento de hallazgos RTF](../rtf/Seguimiento.md)
- **Contribución a la memoria final:** Colaboré en la redacción y revisión de la memoria final, detallando mi trabajo por sprints con sus motivos, decisiones técnicas y evidencias verificables para que quedara reflejada con claridad tanto la parte de código registrada en GitHub como el trabajo previo en reuniones, capturas y documentación compartida.
