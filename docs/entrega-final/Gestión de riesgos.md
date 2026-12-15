# Gestión de riesgos

Versión integrada en el [apartado 3.1 de la Memoria Final](Memoria%20Final.md#31-gestión-de-riesgos). El seguimiento por sprint distingue hechos observados, planes de contingencia y comprobaciones pendientes.

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Gesti%C3%B3n-del-riesgo)

Documento de Gestión de Riesgos: Proyecto "Planificador de Estudios"
**Asignatura:** Ingeniería del Software I (IS1) - UCM
**Metodología:** Scrum (Sprints de 2 semanas)

---

## 1. Introducción
El presente documento define la **estrategia proactiva** de gestión de riesgos para el proyecto "Planificador de Estudios". Basándonos en las directrices de Boehm y la taxonomía del SEI, el objetivo es evitar desastres en el desarrollo mediante la identificación, análisis, priorización y control de los riesgos antes de que los trabajos técnicos estén demasiado avanzados. 

Dado que el proyecto utiliza Scrum, la monitorización de estos riesgos se integrará de forma natural en los eventos propios del marco de trabajo (Sprint Planning, Daily Scrum y Sprint Retrospective).

---

## 2. Identificación del Riesgo
Se han identificado los siguientes elementos de riesgo específicos que podrían comprometer el éxito del proyecto. Se han clasificado según su naturaleza (Proyecto, Técnicos, Negocio/Académico):

### Riesgos del Proyecto
*   **[R1] Subestimación del tiempo de desarrollo:** Al tener Sprints de solo dos semanas y no tener experiencia previa, es altamente probable que las historias de usuario elegidas para desarrollar en un Sprint no puedan terminarse o las planificaciones y estimaciones de tiempo sean erróneas.
*   **[R2] Falta de disponibilidad del equipo:** Bajas por enfermedad o solapamiento con épocas de exámenes parciales en la UCM, reduciendo la capacidad del equipo (5 personas).
*   **[R3] Conflictos de control de versiones:** Pérdida de trabajo o retrasos severos debido a una mala gestión de ramas y *merges* en GitHub por falta de coordinación.

### Riesgos Técnicos
*   **[R4] Inexperiencia con el stack tecnológico / Cambio de tecnologías:** El equipo tuvo que aprender a trabajar con Flask, Python y SQLite. La falta de fluidez del equipo con este nuevo entorno puede generar código ineficiente o retrasos.
*   **[R5] Complejidad del algoritmo de priorización:** El algoritmo que debe calcular los horarios de estudio automáticos teniendo en cuenta clases, entregas y disponibilidad puede ser más difícil de construir y verificar de lo esperado.
*   **[R6] Integración inestable:** Dificultades al conectar de manera fluida el frontend (HTML/CSS/JS) con el backend (Flask) y la persistencia de datos (SQLite).
*   **[R7] Corriente continua de cambios en requisitos:** Ajustes continuos en la definición de qué debe tener el planificador por falta de claridad inicial o por cambios indicados por la docencia.
*   **[R8] Rendimiento de la aplicación:** La base de datos no es capaz de procesar la recarga del calendario semanal con suficiente velocidad si el usuario realiza múltiples modificaciones seguidas.

### Riesgos de Negocio (Contexto Académico)
*   **[R9] Producto no acorde a la rúbrica (Riesgo de estrategia):** Entregar un producto que funciona, pero que no cumple con los criterios obligatorios de evaluación de la asignatura de Ingeniería del Software I.
*   **[R10] Abandono de un miembro clave:** Que uno de los estudiantes del grupo abandone la asignatura y, por tanto, el proyecto, descompensando el esfuerzo del resto.

---

## 3. Análisis del Riesgo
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

## 4. Priorización del Riesgo
El equipo dedica un plan de acción detallado a los riesgos de nivel intolerable (IN) o alto (H). Los riesgos medios, bajos y tolerables se mantienen bajo seguimiento. Con este corte, la matriz, la lista priorizada y el plan de acción coinciden en cinco riesgos: R5, R1, R2, R4 y R9.

**Lista priorizada de riesgos a gestionar (5 riesgos: uno IN y cuatro H):**
1. **[R5]** Complejidad del algoritmo de priorización (Nivel IN).
2. **[R1]** Subestimación de tiempos en Sprints (Nivel H).
3. **[R4]** Inexperiencia técnica por cambio a Flask (Nivel H).
4. **[R2]** Falta de disponibilidad del equipo (Nivel H).
5. **[R9]** Producto no acorde a la rúbrica (Nivel H).

---

## 5. Plan de Reducción, Supervisión y Gestión del Riesgo (RSGR)
A continuación, se detalla el plan de acción para los cinco riesgos priorizados en la sección 4. Para cada riesgo recogimos las medidas preventivas y la alternativa prevista si llegaba a materializarse.

### 5.1 Riesgo 1: [R5] Complejidad del algoritmo de priorización (IN)
*   **5.1.1 Reducción:** El plan inicial preveía un prototipo por etapas. Se comenzará en el Sprint 2 con un algoritmo "ficticio" o de reglas extremadamente simples. Solo se añadirá complejidad matemática en los últimos sprints cuando la base de la app esté estable. 
*   **5.1.2 Supervisión:** El *Product Owner* verificará en cada *Sprint Review* si los resultados arrojados por el algoritmo son válidos. En la *Daily Scrum* se preguntará explícitamente si hay bloqueos en esta lógica.
*   **5.1.3 Gestión (Contingencia):** Si para el penúltimo Sprint el algoritmo sigue sin funcionar correctamente, se "asumirá y degradará" el riesgo: el sistema pasará a permitir únicamente que el usuario asigne sus horas manualmente en bloques predefinidos, eliminando la automatización pero asegurando un producto entregable y funcional.

### 5.2 Riesgo 2: [R1] Subestimación de tiempos en Sprints cortos (H)
*   **5.2.1 Reducción:** Revisión del alcance antes de comprometer las historias. Aplicación estricta del concepto de Producto Mínimo Viable (MVP). Las Historias de Usuario (ej. *Como estudiante, quiero ingresar mis clases...*) se dividirán en subtareas de máximo 1-2 días de esfuerzo.
*   **5.2.2 Supervisión:** Monitoreo activo del trabajo en curso usando el tablero de GitHub Projects (Kanban integrado). El Scrum Master velará por limitar el *Work In Progress (WIP)* para evitar cuellos de botella diarios.
*   **5.2.3 Gestión (Contingencia):** Si al cierre del Sprint 3 se constata que la velocidad del equipo es muy inferior a la estimada, el *Product Owner* reordenará y eliminará Historias de Usuario del *Product Backlog* que aporten menor valor, negociando el alcance final.

### 5.3 Riesgo 3: [R4] Inexperiencia técnica con Flask/Python (H)
*   **5.3.1 Reducción:** Sesiones de "Programación en pareja" (Pair Programming, técnica extrema) entre el miembro con más conocimientos de Python y los que tengan menos. Inversión del Sprint 1 para realizar tutoriales y un "Hello World" con Base de Datos en lugar de desarrollar *features* complejas.
*   **5.3.2 Supervisión:** En las revisiones de código previas a aprobar *Pull Requests* en GitHub. El Scrum Master verificará en las *Sprint Retrospectives* el nivel de confort del equipo con las herramientas.
*   **5.3.3 Gestión (Contingencia):** Si Flask resulta inabarcable en el marco de tiempo, se evitará el riesgo simplificando la arquitectura técnica: se eliminará el backend complejo y se utilizará *LocalStorage* en el navegador o un backend genérico "BaaS" muy básico solo para poder pasar la evaluación.

### 5.4 Riesgo 4: [R2] Falta de disponibilidad del equipo (H).
* **5.4.1 Reducción:** Mantener un **Calendario Global del Equipo** donde cada miembro registre con 2 semanas de antelación las fechas clave de exámenes o entregas universitarias y reducir la capacidad planificada en las reuniones de *Sprint Planning* de aquellas semanas de alta carga académica externa.
* **5.4.2 Supervisión (Métricas y alertas):**
  * Preguntar explícitamente en el *Sprint Planning*: *"¿Cuál es la disponibilidad real de cada miembro en horas para esta semana?"*.
  * Detectar impedimentos de disponibilidad personal durante las reuniones diarias (*Daily Scrum*).
* **5.4.3 Gestión (Plan de contingencia):**
  * Redistribuir las tareas pendientes del miembro afectado entre el resto del equipo o cambiar la carga de un sprint a otro momento con mayor tiempo libre para todos los miembros.

### 5.5 Riesgo 5: [R9] Producto no acorde a la rúbrica (H)
*   **5.5.1 Señal de alerta:** una RTF, la corrección de un sprint o el feedback en clase indica que falta algo que pide la guía de entrega.
*   **5.5.2 Reducción:** en cada *Sprint Review* se repasa la guía de entrega del sprint y se comprueba que cada punto tiene su documento o su enlace. Los hallazgos de las RTF se registran en [Seguimiento de las RTF](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/main/docs/rtf/Seguimiento.md) con responsable y evidencia.
*   **5.5.3 Supervisión:** el *Scrum Master* revisa en la *Sprint Retrospective* qué hallazgos siguen abiertos.
*   **5.5.4 Responsable:** *Scrum Master*, con el apoyo del *Product Owner* para lo que afecte al backlog.
*   **5.5.5 Gestión (Contingencia):** si a una semana de la entrega quedan puntos sin cubrir, el siguiente sprint prioriza esas correcciones sobre funcionalidad nueva; lo que no dé tiempo a corregir se justifica en la memoria con su motivo.

---

## 6. Monitorización de Riesgos dentro del Marco Scrum
Para asegurar que este documento no quede en el olvido, la monitorización y actualización continua se intentarán aplicar según la metodología ágil:

*   **Sprint Planning:** Antes de comprometer el *Sprint Backlog*, el equipo revisará brevemente la tabla de riesgos para asegurar que no se están asumiendo tareas que detonen de golpe los riesgos IN o H.
*   **Daily Scrum:** Se utilizarán las reuniones para comprobar que no existen problemas relacionados a los riesgos mencionados y en su caso, aplicar o buscar soluciones.
*   **Sprint Retrospective:** Se reservarán los últimos 10 minutos para evaluar si la probabilidad o las consecuencias de los riesgos documentados han subido o bajado. Si se detectan nuevos, se actualizará el Plan RSGR.

## 7. Seguimiento de los Riesgos por Sprint

Reconstruimos el seguimiento de riesgos a partir de las revisiones, retrospectivas, planificaciones y evidencias del repositorio. Cuando las fuentes no identifican a la persona que tomó una decisión, registramos la actuación del equipo sin atribuirla a un integrante concreto.

### Sprint 1 (18/09/2026 - 02/10/2026)  

#### Identificación y seguimiento de riesgos

- **R1 - Subestimación del tiempo:** Se observó un ritmo de trabajo inicialmente lento, concentrándose parte de las tareas en la segunda mitad del Sprint.
- **R3 - Control de versiones:** Se detectaron dificultades iniciales en el manejo de las herramientas de GitHub
- **R7 - Cambios en requisitos:** Se identificaron dependencias y solapamientos entre distintas historias de usuario.
- **R9 - Adecuación a la evaluación:** Se identificó la necesidad de adaptar la documentación y la organización del proyecto a la metodología Scrum.

#### Medidas de mitigación y evolución

- Se estableció el Product Backlog inicial mediante Issues de GitHub.
- Se configuró el tablero de seguimiento del trabajo.
- Se definieron criterios de aceptación para las historias de usuario.
- Se identificó la necesidad de distribuir mejor las tareas durante los siguientes Sprints.

**Evaluación al cierre:** Se alcanzaron los objetivos de planificación inicial. Los riesgos R1 y R7 permanecen activos, mientras que R3 comienza a mitigarse mediante la familiarización con GitHub.

### Sprint 2 (02/10/2026 - 20/10/2026)

#### Identificación y seguimiento de riesgos

- **R1 - Subestimación del tiempo:** El tiempo necesario para desarrollar las historias de usuario fue superior al estimado inicialmente. HU01 y HU23 quedaron pendientes de finalizar.
- **R4 - Inexperiencia tecnológica:** La falta de experiencia con Python, Flask, JavaScript y SQLite dificultó el desarrollo inicial.
- **R6 - Integración Frontend/Backend:** La comunicación entre las interfaces, el servidor y la base de datos supuso una dificultad técnica durante la puesta en marcha.
- **R7 - Cambios en requisitos:** Se concretó el alcance de las funcionalidades iniciales conforme avanzaba el desarrollo.

#### Medidas de mitigación y evolución

- Se consolidó la elección de Flask, Python, SQLite, HTML, CSS y JavaScript como tecnologías del proyecto.
- Se completó la integración inicial entre el frontend, el backend y la base de datos.
- Se finalizaron las historias HU20, HU21 y HU27.
- Se trasladaron las historias HU01 y HU23 al siguiente Sprint.
- Se propuso mejorar las estimaciones y la comprensión del código desarrollado con asistencia de IA.

**Evaluación al cierre:** R1 y R4 se materializaron parcialmente, provocando retrasos en el desarrollo. R6 se mitigó mediante la integración funcional de los componentes. Se mantiene la supervisión de estos riesgos en el siguiente Sprint.

### Sprint 3 (20/10/2026 - 03/11/2026)

#### Identificación y seguimiento de riesgos

- **R1 - Subestimación del tiempo:** La incorporación de pruebas unitarias aumentó la carga de trabajo inicialmente prevista.
- **R2 - Disponibilidad del equipo:** La proximidad de los exámenes universitarios condicionó la capacidad del equipo.
- **R4 - Inexperiencia tecnológica:** Fue necesario adquirir conocimientos sobre unittest, Jest y Test Driven Development (TDD).
- **R9 - Adecuación a la evaluación:** Se identificó la necesidad de mejorar las pruebas automatizadas y completar documentación conforme al feedback recibido en clase. 

#### Medidas de mitigación y evolución

- Se redujo el Sprint Backlog para ajustarlo a la disponibilidad real del equipo.
- Se finalizaron las historias HU01 y HU23, pendientes del Sprint anterior.
- Se incorporaron pruebas unitarias tanto para el frontend como para el backend.
- Se mejoraron los comentarios del código y la documentación existente.
- Se planteó continuar utilizando TDD en las siguientes funcionalidades.

**Evaluación al cierre:** Los riesgos R1, R2 y R4 fueron mitigados parcialmente mediante una planificación más realista y la reducción del alcance. R9 disminuyó gracias a la incorporación de pruebas y mejoras documentales. Se completaron los objetivos del Sprint.

### Sprint 4 (03/11/2026 - 17/11/2026)

#### Identificación y seguimiento de riesgos

- **R1 - Subestimación del tiempo:** Las tareas relacionadas con la implementación del horario de clases consumieron más tiempo del previsto, quedando HU07 pendiente.
- **R5 - Complejidad del algoritmo de priorización:** Se identificó la necesidad de consolidar las funcionalidades de gestión académica antes de desarrollar la generación automática del plan.
- **R6 - Integración Frontend/Backend:** La incorporación de nuevas funcionalidades requirió cambios coordinados en la interfaz, la API y la base de datos.
- **R7 - Cambios en requisitos:** Se detectaron dependencias entre la gestión del horario de clases y la implementación del calendario semanal.
#### Medidas de mitigación y evolución

- Se priorizó la finalización del horario de clases (HU05) frente al desarrollo simultáneo del calendario semanal.
- Se completaron HU04, HU05, HU12, HU19 y HU26.
- Se incorporaron validaciones de datos y pruebas unitarias para las nuevas funcionalidades.
- Se corrigió la incidencia #48, relacionada con la introducción de fechas límite anteriores al día actual.
- Se trasladó HU07 al Sprint 5 para completar las funcionalidades necesarias antes de generar automáticamente el plan de estudio.

**Evaluación al cierre:** R1 volvió a materializarse parcialmente, provocando el aplazamiento de una historia de usuario. R6 se mitigó mediante las validaciones y pruebas incorporadas. R5 permanece como riesgo prioritario de cara al siguiente Sprint.

### Sprint 5 (17/11/2026 - 01/12/2026)  

#### Identificación y seguimiento de riesgos

- **R5 - Complejidad del algoritmo de priorización:** Se materializaron dificultades para distribuir las horas disponibles considerando objetivos semanales, prioridades, dificultad, exámenes y entregas.
- **R6 - Integración Frontend/Backend:** Se detectaron inconsistencias visuales y problemas de integración de determinadas funcionalidades con el modo oscuro.
- **R7 - Cambios en requisitos:** La revisión de las historias de usuario permitió detectar solapamientos, dependencias y criterios de aceptación mejorables.
- **R9 - Adecuación a la evaluación:** Las Revisiones Técnicas Formales pusieron de manifiesto aspectos del código, documentación y gestión que debían corregirse.
- **R1 - Subestimación del tiempo:** Las tareas derivadas de las RTF añadieron carga de trabajo y dificultaron la coordinación con otros grupos.

#### Medidas de mitigación y evolución

- Se implementó el algoritmo de generación automática del plan de estudio mediante un desarrollo incremental.
- Se ampliaron las pruebas unitarias para comprobar la distribución de horas, prioridades, objetivos semanales y restricciones horarias.
- Se completó HU07, pendiente del Sprint anterior.
- Se revisaron las historias de usuario conforme a los criterios INVEST, identificando duplicidades y dependencias innecesarias.
- Se realizaron Revisiones Técnicas Formales y se documentaron sus hallazgos y propuestas de corrección.
- Se incrementó la frecuencia de los commits para facilitar el seguimiento de los cambios.

**Evaluación al cierre:** R5 se considera mitigado parcialmente tras la implementación del planificador y sus pruebas, aunque requiere supervisión ante futuras modificaciones. R7 y R9 disminuyen gracias a la revisión documental y las RTF. R1 permanece bajo seguimiento hasta la entrega final.

#### Estado general de los riesgos tras el Sprint 5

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

### Sprint Final · Seguimiento a 12 de diciembre de 2026

[Contraste del 15 de diciembre con las actuaciones de cada sprint y su autoría](Matriz-de-evidencias.md).

Durante la preparación de la entrega pudimos comprobar dos riesgos con casos concretos. Para R5, una prueba plantea una demanda de 600 minutos y una disponibilidad de 420. El resultado tiene que conservar los dos valores que importan al estudiante: 420 minutos asignados y 180 que siguen sin caber. Si cambiamos el reparto, ese ejemplo permite detectar que se han perdido minutos aunque la semana siga apareciendo en pantalla. [Pruebas del reparto de horas](../../tests/test_reparto_horas.py)

Para R6, el hallazgo G5-04 nos llevó a comprobar qué pasaba con las actividades al borrar una asignatura. Con un examen asociado se rechazó el borrado. Sin examen, se pudo borrar la asignatura y se conservaron la tarea y la entrega. La comprobación se hizo sobre una copia de SQLite con datos ficticios. Para R9 quedó verificada la corrección de la matriz de riesgos. En el cambio de G5-08 aceptamos el riesgo de integrarlo directamente tras ejecutar las pruebas de objetivos, reparto y visualización. Registramos esta excepción a la revisión por pares en G4-G-01 y G5-14. [Seguimiento de las RTF](../rtf/Seguimiento.md)

A esta fecha, R8 sigue sin una medición específica de rendimiento y en el seguimiento de R10 no consta la salida de ningún integrante. La comprobación de la versión que se publique y el resultado de la revisión entre compañeros corresponden al cierre del sprint. [Verificación de la release](Verificacion-de-la-release.md)
