# Reflexión final sobre las estimaciones de esfuerzo (Sprints 1–5)

Este documento desarrolla el [apartado 4 de la Memoria Final](Memoria%20Final.md#4-reflexión-sobre-las-estimaciones). Las duraciones registradas fueron de 14 días naturales salvo el Sprint 2 (18 días). Las estimaciones en días no permiten deducir horas reales ni el error porcentual de esfuerzo.


## 1. Contexto: Cómo se realizó la estimación inicial en `Historias_de_usuario.md`

Al inicio del proyecto, durante la elaboración del *Product Backlog* inicial recogido en `Historias_de_usuario.md`, el equipo asignó a cada Historia de Usuario una **estimación de tiempo expresada en días** acompañada de una breve justificación cualitativa. Esa primera planificación se llevó a cabo en un momento en el que **todavía no se habían impartido los contenidos teóricos de estimación de proyectos software** y en el que el grupo carecía de experiencia previa desarrollando de forma conjunta bajo Scrum.

Como resultado, la estimación inicial presentó las siguientes características:

* **Estimación intuitiva y puntual:** Se asignó un único valor determinista (por ejemplo, `1 día`, `2 días`, `3 días`) basado en la percepción subjetiva de dificultad aparente de cada historia, sin analizar escenarios alternativos ni márgenes de incertidumbre.
* **Uso de «días» como unidad híbrida e imprecisa:** Se empleó el «día» sin distinguir si representaba **duración calendario** (días naturales transcurridos) o **esfuerzo efectivo** (horas reales de trabajo dedicadas por una persona).
* **Ausencia de información histórica y métricas:** Tal y como establece la teoría de estimación, planificar con precisión requiere *experiencia, buena información histórica y métricas calibradas*; al arrancar el proyecto desde cero, el equipo no disponía de ninguna línea base (*baseline*) sobre su velocidad real de desarrollo.
* **Visión centrada únicamente en la codificación:** Las justificaciones iniciales tendían a valorar cuánto costaría «programar la funcionalidad básica» (crear una tabla, un formulario o una ruta en Flask), pasando por alto el esfuerzo asociado al diseño de interfaz, la integración entre frontend y backend, el tratamiento de casos límite, las pruebas automatizadas y la documentación.

---

## 2. Diagnóstico crítico: Por qué falló el enfoque inicial y sus consecuencias

Al contrastar la forma en que se estimó inicialmente con los fundamentos de *Estimación en Proyectos Software* y con la evidencia real de los cinco Sprints ejecutados, se identifican cuatro causas principales que explican las desviaciones sufridas:

### 2.1. Confusión entre esfuerzo efectivo (`ph` / `pd`) y duración calendario (días)
En ingeniería del software, **1 persona-día (`pd`)** equivale formalmente a una jornada laboral completa de **8 personas-hora (`ph`)** ($1\text{ pd} = 8\text{ ph}$). Sin embargo, en un proyecto universitario donde los integrantes compaginan la asignatura con otras materias, clases y exámenes, un «día de calendario» no equivale a 8 horas de desarrollo continuo, sino a una fracción reducida (habitualmente entre $1,5$ y $3$ horas efectivas).

Al estimar las historias en «días» sin traducirlas a **horas-persona reales**, una historia estimada en `2 días` se interpretaba mentalmente como 16 horas de trabajo, cuando en la práctica el equipo solo podía dedicarle unas 4 o 5 horas en ese intervalo. Esta discrepancia provocó una **subestimación sistemática del tiempo necesario** para cerrar las historias dentro del plazo previsto.

### 2.2. Subestimación por omitir actividades del proceso completo (DoD)
La técnica de **descomposición basada en el proceso** demuestra que la codificación pura representa solo una fracción del esfuerzo total de desarrollo; el análisis, el diseño, la depuración y especialmente las **pruebas** consumen un porcentaje muy elevado del tiempo total.

En nuestras estimaciones iniciales:
* No se contabilizó el tiempo de **escritura y mantenimiento de pruebas unitarias y de interfaz** (que la review del Sprint 5 cifró en 21 suites con 178 tests en Python y 157 tests en Jest).
* Se infravaloró el coste de **integración y depuración en frontend JavaScript vanilla**, donde surgieron regresiones de estado y problemas visuales (como la extensión del modo oscuro a todas las vistas o los fallos en formularios dinámicos).
* Tampoco se incluyó el esfuerzo de **revisión documental y trazabilidad** exigido por la *Definition of Done* (DoD) y las Revisiones Técnicas Formales (RTFs).

### 2.3. Complejidad oculta e inestabilidad de requisitos iniciales
La precisión de toda estimación depende directamente de la **estabilidad de los requisitos** y de una correcta delimitación del **ámbito del software** (funciones, rendimiento y restricciones). Al principio, varias Historias de Usuario estaban redactadas con un nivel de granularidad demasiado amplio o presentaban solapamientos (*overlap*) y dependencias implícitas.

El ejemplo más representativo fue el **motor de planificación automática de horas de estudio (`planificador.py`)**: inicialmente se estimó como una historia de cálculo estándar, pero al implementarla se comprobó que combinar disponibilidad horaria, clases fijas, objetivos semanales por asignatura, prioridad, dificultad y proximidad de exámenes implicaba una complejidad algorítmica muy superior a la prevista, exigiendo múltiples iteraciones de rediseño y pruebas específicas.

### 2.4. Impacto real en el desarrollo: retrasos y ajuste de alcance
La subestimación generalizada de las historias tuvo consecuencias directas en la ejecución de los Sprints:
1. **Arrastre de historias entre iteraciones:** Varias historias comprometidas para una semana no pudieron cerrarse bajo los criterios de la DoD en el plazo previsto y tuvieron que completarse o estabilizarse en el Sprint siguiente.
2. **Sprints dedicados a estabilización y deuda técnica:** Los Sprints 4 y 5 tuvieron que absorber un volumen significativo de trabajo no previsto inicialmente: auditoría **INVEST** para dividir historias solapadas, corrección de defectos detectados en las RTFs y ampliación de baterías de tests de regresión.
3. **Recorte controlado de alcance al cierre:** En el tramo final del cuatrimestre, al sumarse la carga de exámenes de otras asignaturas, fue necesario priorizar la calidad y estabilidad del núcleo funcional y posponer historias de ampliación secundaria (`HU10`, `HU14`, `HU15`, `HU18` y `HU43`).

---

## 3. Cómo habría sido mejor estimar: Propuesta metodológica

Con los conocimientos adquiridos en la asignatura y la experiencia acumulada tras desarrollar el producto, el equipo habría abordado la estimación de las Historias de Usuario aplicando las siguientes prácticas:

| Dimensión | Cómo se hizo inicialmente (`Historias_de_usuario.md`) | Cómo habría sido mejor hacerlo (Enfoque recomendado) |
| :--- | :--- | :--- |
| **Unidad de medida** | **Días calendario** sin equivalencia horaria definida. | **Horas-persona (`ph`)** para subtareas técnicas ($\le 6\text{–}8\text{ h}$) combinadas con **Puntos de Historia** relativos (escala de Fibonacci) para dimensionar la complejidad de cada HU. |
| **Granularidad previa** | Estimación directa sobre historias amplias o con solapamientos. | Refinamiento previo mediante **3 C** e **INVEST** para dividir historias grandes en cortes verticales pequeños, independientes y verificables antes de estimar. |
| **Técnica de cálculo** | Valor único determinista basado en intuición optimista. | **Descomposición dual**: dividir la historia por actividades del proceso (Diseño, Backend, Frontend, Tests, Documentación) y estimar cada bloque con **tres valores** ($V_o, V_m, V_p$). |
| **Gestión de incertidumbre** | Sin margen explícito para imprevistos ni escenarios de riesgo. | Cálculo del **Valor Esperado ponderado** $VE = \frac{V_o + 4V_m + V_p}{6}$ junto con un *buffer* del 15–20 % para integración y depuración. |
| **Momento y calibración** | Estimación fija al principio de todo el proyecto sin datos previos. | **Estimación progresiva (*Rolling Wave*)**: retrasar la estimación detallada hasta el *Sprint Planning* inmediato y calibrar la capacidad semanal usando la **velocidad histórica real** de los Sprints previos. |

### 3.1. Por qué «día» era una unidad ambigua para el trabajo del sprint
En iteraciones de tan solo **7 días naturales**, el «día» es una unidad demasiado gruesa y ambigua:
* En un sprint de siete días, un día natural representa aproximadamente el 14 % del calendario. El impacto sobre el esfuerzo disponible depende de las horas que pueda dedicar el equipo.
* No permite distinguir si una historia exige 2 horas de programación o una jornada completa de 8 horas.
* Habría sido mucho más efectivo emplear **Puntos de Historia** para comparar el tamaño relativo entre historias (tomando como referencia `1 punto` = un CRUD sencillo con su ruta Flask, vista JS y tests, frente a `5` u `8 puntos` para la heurística de planificación) y desglosar cada historia seleccionada en el *Sprint Planning* en **tareas medidas en horas efectivas (`ph`)**.

### 3.2. Aplicación de la estimación en tres puntos ($VE$) y descomposición del proceso
Para evitar el sesgo optimista en historias con incertidumbre técnica, cada tarea descompuesta habría debido estimarse mediante un **valor optimista ($V_o$)**, un **valor más probable ($V_m$)** y un **valor pesimista ($V_p$)**:

$$VE = \frac{V_o + 4V_m + V_p}{6}$$

Por ejemplo, en una historia compleja como el reparto automático de horas de estudio (`planificador.py`), considerar un escenario optimista ($V_o = 4\text{ ph}$), uno probable ($V_m = 8\text{ ph}$) y uno pesimista ante conflictos de restricciones ($V_p = 18\text{ ph}$) habría arrojado un valor esperado de $VE = 9\text{ ph}$ (más de una jornada completa de trabajo efectivo por persona), reflejando desde el principio su verdadera envergadura en lugar de subestimarla en «1 o 2 días».

---

## 4. Evolución de las Estimaciones a lo Largo de los Sprints (Sprints 1–5)

A pesar de las deficiencias del punto de partida, el ciclo iterativo de **Scrum** (*Sprint Planning*, *Sprint Review* y *Sprint Retrospective*) permitió que el equipo aprendiera de sus propias desviaciones y mejorara progresivamente la precisión de sus estimaciones:

1. **Sprint 1 — Estimación intuitiva y choque con la realidad tecnológica:**
   * Las primeras 20 historias se estimaron en días sin histórico previo. Al planificar la primera semana, el equipo advirtió rápidamente que el stack tecnológico planteado inicialmente (React + TypeScript + Node.js + PostgreSQL) habría disparado los tiempos de configuración muy por encima de la duración de los Sprints. Pivotar a **Python + Flask + SQLite + JS vanilla** fue la primera decisión correctiva para ajustar el esfuerzo real al calendario disponible.
2. **Sprint 2 — Primeras métricas empíricas y costes ocultos de integración:**
   * Al desarrollar la base de datos (`backend/db.py`), autenticación y CRUDs iniciales, se comprobó que las historias estimadas en `1–2 días` requerían más tiempo debido a conflictos de integración en Git y ajustes entre rutas backend y formularios HTML/JS. En la retrospectiva se acordó modularizar el código por dominios y añadir margen de integración en las siguientes estimaciones.
3. **Sprint 3 — Reconocimiento del peso de la lógica algorítmica y las pruebas:**
   * El desarrollo del planificador (`planificador.py`) y la gestión de tareas/exámenes evidenció que las historias con lógica de negocio compleja no pueden estimarse igual que las vistas de consulta. A partir de este Sprint, el equipo empezó a incluir explícitamente dentro del esfuerzo estimado el tiempo necesario para diseñar casos límite y escribir pruebas unitarias en Python y Jest.
4. **Sprint 4 — Refinamiento INVEST y descomposición tras las RTFs:**
   * Gracias a las Revisiones Técnicas Formales (RTFs) cruzadas y a la auditoría **INVEST** del catálogo, se detectaron historias sobredimensionadas o solapadas (`HU03` absorbida en `HU04`, `HU08`/`HU42` en `HU06`/`HU07`). Al dividir y acotar mejor las historias, las estimaciones pasaron a hacerse sobre unidades más pequeñas, independientes y homogéneas.
5. **Sprint 5 — Planificación calibrada por velocidad histórica y capacidad real:**
   * En la última iteración, el equipo ya contaba con el registro histórico de cuatro Sprints anteriores y podía contrastar los compromisos anteriores con la disponibilidad prevista en diciembre. Esto dio más referencias para estimar el esfuerzo de estabilización del modo oscuro, la resolución de incidencias (`#48`), el ajuste final del algoritmo de reparto de horas y la consolidación de las suites de pruebas, cuyos resultados se registran por versión, logrando cumplir los objetivos comprometidos para el cierre del proyecto.

---

### 4.1. Qué se puede comprobar en los backlogs y las reviews

El proyecto no dispone de un registro completo de horas efectivas por historia. La comparación que sí podemos hacer es entre el alcance seleccionado al principio del sprint y lo que su review da por completado.

| Sprint | Selección y resultado | Lectura para la estimación |
|---|---|---|
| [1](../sprint-backlogs/Sprint-1-Backlog.md) | Preparación del proyecto y definición del backlog. | Sin un compromiso comparable de funcionalidades, no procede calcular un porcentaje. |
| [2](../sprint-backlogs/Sprint-2-Backlog.md) | 3 de 5 HU (60 %). HU01 y HU23 quedaron pendientes. | Registro, acceso y To-Dos se completaron. La integración consumió parte del margen disponible para las otras dos historias. |
| [3](../sprint-backlogs/Sprint-3-Backlog.md) | 2 de 2 HU (100 %). Se completaron HU01 y HU23. | Reducir la selección permitió cerrar el arrastre y dedicar esfuerzo a pruebas y documentación durante los exámenes. |
| [4](../sprint-backlogs/Sprint-4-Backlog.md) | 5 de 6 HU (83,3 %). Estimación conjunta orientativa de 9 días de esfuerzo. | HU07 pasó al sprint siguiente. Para presentar el calendario semanal hacía falta integrar el resultado del motor de planificación. |
| [5](../sprint-backlogs/Sprint-5-Backlog.md) | 10 HU seleccionadas, con 15 días de esfuerzo estimados. La review recoge los objetivos funcionales alcanzados, incluido el calendario. | El cierre formal de cada HU requiere contrastar sus criterios de aceptación y su issue. |

El 60 % del Sprint 2 significa que se terminaron tres de las cinco historias seleccionadas. No permite deducir que el esfuerzo se subestimara en un 40 %: las historias tenían tamaños distintos y faltan las horas reales. HU01, HU23 y HU07 aparecen en dos compromisos de sprint, pero cada una aporta una sola funcionalidad al producto. Para medir el error temporal en otro proyecto, conservaríamos por tarea la estimación inicial y el esfuerzo real con la misma unidad, y revisaríamos las diferencias en la retrospectiva.

## 5. Conclusión

La experiencia del proyecto demuestra que **estimar software sin datos históricos ni descomposición técnica conduce inevitablemente al optimismo y a la subestimación**. Aunque las estimaciones iniciales en días registradas en `Historias_de_usuario.md` quedaron desfasadas frente al esfuerzo real invertido, conservarlas y contrastarlas con la evolución posterior permite evidenciar uno de los principios fundamentales de la ingeniería del software: la estimación no es una predicción estática realizada al inicio, sino un **proceso continuo de calibración empírica** que mejora a medida que el equipo refina sus requisitos, mide su velocidad real e incorpora todas las actividades de calidad dentro de cada incremento.
