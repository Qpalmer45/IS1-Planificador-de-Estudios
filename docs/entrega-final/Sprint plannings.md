# Sprint Plannings

Recopilación alineada con el [apartado 2.5 de la Memoria Final](Memoria%20Final.md#25-sprint-plannings). Las páginas de la wiki enlazadas conservan el registro de cada sprint.

## Sprint 1 - Diseño y Definición del Backlog. Historias de usuario.

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-1)

Establecer la visión general de la idea del proyecto, además de sus funcionalidad y product backlog inicial:
* Definir las Historias de Usuario iniciales del Product Backlog y registrarlas como Issues en GitHub.
* Configurar el tablero Kanban en GitHub Projects para gestionar el flujo de trabajo (Workflow).
* Empezar la documentación en GitHub (además de las Historias de Usuario, el read.me, licencia, etc).  
No hay un Sprint backlog pues es en este primer Sprint en el que desarrollaremos las Historias de Usuario que tomaremos para realizar en los siguientes.

## Sprint 2 — Selección de tecnologías y diseño inicial

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-2)

Seleccionar la pila tecnológica de la aplicación e implementar/diseñar la estructura base y las funcionalidades de registro, inicio de sesión, lista de To-Dos, gestión de asignaturas y apartado individual por asignatura.

- Sprint Goal: Seleccionar tecnologías, definir la arquitectura base y diseñar/desarrollar registro, inicio de sesión, To-Dos, gestión de asignaturas y apartado individual por asignatura.
- Sprint Backlog completo: HU01, HU20, HU21, HU23 y HU27.
- Capacidad estimada: 6 días de trabajo distribuidos entre los 5 integrantes del equipo.
- Plan de ejecución: El equipo se autoorganiza dividiendo las historias en tareas de interfaz (HTML/CSS/JS) y API backend (Flask/Python) asignadas en el tablero Kanban.
- Seguimiento: Inspección diaria en los Daily Scrums de 15 minutos mediante el seguimiento de las tarjetas en el tablero de GitHub Projects.

## Sprint 3 — Pruebas unitarias y nuevas funcionalidades

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-3)

Codificar pruebas unitarias para el código ya hecho en anteriores Sprints y estar seguros de que se pasan estos tests, además de comentarlo para mejor entendimiento y trabajo con este. En caso de encontrar errores con estos tests, modificar el código para que se pasen. También arreglar y completar partes de la documentación según el feedback dado en clase y continuar con el desarrollo de la aplicación web implementando más historias de usuario (HU01 y HU23 sobre la gestión de asignaturas).

- Sprint Goal: las metas mencionadas en el anterior apartado.
 - Sprint backlog completo: HU01, HU23, test unitarios.
 - Plan de ejecución: se intentarán corregir los errores anteriores lo antes posible para poder trabajar correctamente en el desarrollo de nuevo código. Las nuevas historias de usuario a desarrollar se harán con el método de Test Driven Development, usando test unitarios que también se harán para el código ya hecho, repartiendo esta responsabilidad entre todos los integrantes del grupo.
 - Seguimiento: se seguirá usando el seguimiento de las tarjetas en el tablero de GitHub Projects para ver la progresión del trabajo y Daily Scrums cuando sea posible ya sea en persona (en clase) o brevemente por chat grupal.

## Sprint 4 — Gestión académica por asignatura, tareas, recordatorios y planificación horaria

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-4)

Continuar añadiendo funcionalidades a la aplicación, en concreto en relación con la creación de un horario semanal y un calendario, así como completar el apartado de gestión de asignaturas con la gestión individual de cada una de ellas dentro de su pestaña personal (tareas, entregas, temario, recordatorios, dificultad y prioridad).

- **Sprint Goal:** Completar la gestión académica individual dentro de cada asignatura (tareas, entregas, temario, recordatorios, dificultad y prioridad) e incorporar la creación de horario de clases y calendario semanal.
- **Sprint Backlog completo:** HU04, HU05, HU07, HU12, HU19 y HU26.
- **Plan de ejecución:** El equipo divide el trabajo entre las funcionalidades internas del apartado de asignaturas (HU04, HU12, HU19, HU26) y el bloque de planificación temporal (HU05 y HU07), desarrollando tanto la capa de servidor (Flask/SQLite) como la interfaz (HTML/CSS/JS) y sus pruebas unitarias.
- **Seguimiento:** Revisión periódica del avance y resolución de bloqueos mediante reuniones de seguimiento del equipo y actualización del estado de las tarjetas en GitHub Projects.

## Sprint 5

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-5)

El objetivo de este Sprint va a ser continuar con la implementación de historias de usuario, centrándonos en la generación de un plan de estudio ahora que ya están otras funcionalidades que la complementan/apoyan, y acompañándolo con otras historias de usuarios como las diseñadas para la accesibilidad o personalización de la aplicación web.

El Sprint backlog propuesto anteriormente fue elegido para cumplir el Sprint goal, intentando implementar estas funcionalidad usando TDD trabajando todo el equipo en ellas. Se ha elegido una mayor cantidad de historias de usuario en comparación a otros Sprints, pero estimamos que se podrán realizar todas gracias a la mayor familiaridad con el flujo de trabajo. También aplicaremos de mejor manera la metodología de "commit intensive" intentando subir al repositorio remoto los cambios que hagamos de forma mas frecuente.

## Qué cambiamos de un sprint al siguiente

En la retrospectiva del [Sprint 1](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-1) apuntamos algo bastante concreto: sabíamos cuánto duraba el sprint y, aun así, buena parte del trabajo se nos quedó para la segunda mitad. Para el [Sprint 2](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-2) pusimos una cifra a nuestra disponibilidad. Calculamos seis días de trabajo entre los cinco integrantes y escogimos cinco historias. Al llegar a la review se podía crear una cuenta, iniciar sesión y usar la lista de To-Dos. Las otras dos historias, la gestión de asignaturas (HU01) y la pantalla de cada asignatura (HU23), ya tenían su pestaña en la aplicación, pero seguían en progreso. Esa diferencia entre tener la pantalla y poder enseñar la funcionalidad completa fue importante para decidir por dónde seguir.

El [Sprint 3](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-3) empezó, por tanto, con dos historias que ya conocíamos. Con los exámenes cerca, decidimos terminarlas y dedicar el resto del esfuerzo a probar lo que llevábamos hecho. Era la primera vez que preparábamos pruebas unitarias para este proyecto. Tuvimos que aprender a usar unittest para el backend y Jest para el frontend, además de pensar qué debía comprobar cada prueba. Al cierre pudimos enseñar la gestión de asignaturas y su apartado individual, y quedaron pruebas para volver a comprobar funciones de sprints anteriores. Si se mira solo el número de historias cerradas, se pierde una parte importante del trabajo de esas semanas.

Para el [Sprint 4](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-4) volvimos a ampliar el backlog. Esta vez ya contábamos con las pruebas al planificar cada funcionalidad. El ajuste más claro llegó al final, con dos historias que en el backlog podían parecer muy parecidas. HU05 servía para registrar las horas en las que el alumno tenía clase. HU07 debía mostrar las sesiones que le correspondía estudiar durante la semana. Cerrar bien el horario de clases nos llevó el margen que quedaba, así que dejamos el calendario de estudio para el sprint siguiente. En la review quedó identificado qué podía hacer ya el usuario y qué pantalla seguía pendiente.

En el [Sprint 5](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-5) retomamos ese calendario junto con el generador del plan (HU06). Las dos historias se entienden mejor con un ejemplo: si un alumno tiene clase el lunes por la mañana y una entrega el jueves, el generador tiene que respetar las horas ocupadas y tener en cuenta el plazo al repartir el estudio. Después, el alumno necesita ver en qué día y a qué hora le ha quedado cada sesión. Eso es lo que aportaba el calendario. También se podían bloquear horas en una fecha concreta. Si ese mismo alumno quería reservar todos los lunes por la tarde de forma recurrente, seguía pendiente HU02. La distinción importa al leer el cierre del sprint porque «configurar la disponibilidad» podría referirse a cualquiera de las dos cosas.

También hubo propuestas que quedaron a medias en la documentación. En la retrospectiva del Sprint 4 propusimos asignar responsables desde el primer día y fijar controles a mitad del sprint. En el planning del Sprint 5 sí aparece el compromiso de subir cambios al repositorio con más frecuencia, y la retrospectiva posterior recoge que lo hicimos. En cambio, al volver a ese planning no podemos saber quién iba a revisar cada bloque ni en qué fecha. Para otro sprint, dejar esos dos datos al lado de cada tarea nos habría permitido comprobar después si detectamos los retrasos a tiempo.

## Resumen de cómo influyeron las estimaciones en los plannings

Las estimaciones iniciales no permitieron distribuir con precisión el trabajo por sprints: se expresaron en días, sin distinguir esfuerzo efectivo y duración calendario, y no llevaban registrado el tiempo real empleado. Incluso así, el equipo pudo utilizar las reviews y retrospectivas para ajustar los plannings posteriores:

* Después del Sprint 2 se redujo el alcance del Sprint 3. Al arrastrar HU01 y HU23, se seleccionaron esas dos historias junto con pruebas y documentación, y ambas pudieron cerrarse.
* El Sprint 4 amplió de nuevo el backlog y dejó HU07 pendiente. Al planificar el Sprint 5 se comprobó que el calendario dependía de tener cerrado el motor de planificación y las restricciones horarias.
* En el Sprint 5 se volvió a incluir un alcance mayor porque el equipo ya tenía experiencia con las tecnologías, las pruebas y la integración. La revisión confirma que el sprint terminó sin arrastrar HU previstas a otro sprint, aunque no permite medir cuánta diferencia hubo entre el esfuerzo estimado y el real.

La evolución detallada de las estimaciones, sus causas y la propuesta metodológica se analiza en el apartado [4. Reflexión sobre las estimaciones](Memoria%20Final.md#4-reflexión-sobre-las-estimaciones).

## Sprint Final · plan de entrega

El [plan original](../Guia_Sprint_Final_IS1.pdf) preveía preparar las correcciones de las RTF, la memoria y un posible despliegue. El objetivo interno de ese plan era el 15 de diciembre y la entrega oficial mediante una release vence el 18. El equipo decidió aplazar el alojamiento público y entregar con instrucciones de [arranque local](Memoria%20Final.md#cómo-ejecutar-studyplan-en-local). El [backlog del Sprint Final](Sprint%20backlogs.md#sprint-final--seguimiento-del-cierre) resume el alcance y distingue lo documentado de lo pendiente.
