# Sprint 1 - Diseño y Definición del Backlog. Historias de usuario.
## Objetivo del Sprint (Sprint Goal)  
Establecer la visión general de la idea del proyecto, además de sus funcionalidad y product backlog inicial:
* Definir las Historias de Usuario iniciales del Product Backlog y registrarlas como Issues en GitHub.
* Configurar el tablero Kanban en GitHub Projects para gestionar el flujo de trabajo (Workflow).
* Empezar la documentación en Github (además de las Historias de Usuario, el read.me, licencia, etc).  
No hay un Sprint backlog pues es en este primer Sprint en el que desarrollaremos las Historias de Usuario que tomaremos para realizar en los siguientes.  

# Sprint 2 — Selección de tecnologías y diseño inicial
## Objetivo del sprint (Sprint Goal)
Seleccionar la pila tecnológica de la aplicación e implementar/diseñar la estructura base y las funcionalidades de registro, inicio de sesión, lista de To-Dos, gestión de asignaturas y apartado individual por asignatura.  
## Sprint Planning
- Sprint Goal: Seleccionar tecnologías, definir la arquitectura base y diseñar/desarrollar registro, inicio de sesión, To-Dos, gestión de asignaturas y apartado individual por asignatura.
- Sprint Backlog completo: HU01, HU20, HU21, HU23 y HU27.
- Capacidad estimada: 6 días de trabajo distribuidos entre los 5 integrantes del equipo.
- Plan de ejecución: El equipo se autoorganiza dividiendo las historias en tareas de interfaz (HTML/CSS/JS) y API backend (Flask/Python) asignadas en el tablero Kanban.
- Seguimiento: Inspección diaria en los Daily Scrums de 15 minutos mediante el seguimiento de las tarjetas en el tablero de GitHub Projects.  

# Sprint 3 — Pruebas unitarias y nuevas funcionalidades  
## Objetivo del sprint (Sprint Goal)
Codificar pruebas unitarias para el código ya hecho en anteriores Sprints y estar seguros de que se pasan estos tests, además de comentarlo para mejor entendimiento y trabajo con este. En caso de encontrar errores con estos tests, modificar el código para que se pasen. También arreglar y completar partes de la documentación según el feedback dado en clase y continuar con el desarrollo de la aplicación web implementando más historias de usuario (HU01 y HU23 sobre la gestión de asignaturas).
## Sprint Plannning
 - Sprint Goal: las metas mencionadas en el anterior apartado.
 - Sprint backlog completo: HU01, HU23, test unitarios.
 - Plan de ejecución: se intentarán corregir los errores anteriores lo antes posible para poder trabajar correctamente en el desarrollo de nuevo código. Las nuevas historias de usuario a desarrollar se harán con el método de Test Driven Development, usando test unitarios que también se harán para el código ya hecho, repartiendo esta responsabilidad entre todos los integrantes del grupo.
 - Seguimiento: se seguirá usando el seguimiento de las tarjetas en el tablero de GitHub Projects para ver la progresión del trabajo y Daily Scrums cuando sea posible ya sea en persona (en clase) o brevemente por chat grupal. 

 # Sprint 4 — Gestión académica por asignatura, tareas, recordatorios y planificación horaria
 ## Objetivo del sprint (Sprint Goal)
Continuar añadiendo funcionalidades a la aplicación, en concreto en relación con la creación de un horario semanal y un calendario, así como completar el apartado de gestión de asignaturas con la gestión individual de cada una de ellas dentro de su pestaña personal (tareas, entregas, temario, recordatorios, dificultad y prioridad).
## Sprint Planning
- **Sprint Goal:** Completar la gestión académica individual dentro de cada asignatura (tareas, entregas, temario, recordatorios, dificultad y prioridad) e incorporar la creación de horario de clases y calendario semanal.
- **Sprint Backlog completo:** HU04, HU05, HU07, HU12, HU19 y HU26.
- **Plan de ejecución:** El equipo divide el trabajo entre las funcionalidades internas del apartado de asignaturas (HU04, HU12, HU19, HU26) y el bloque de planificación temporal (HU05 y HU07), desarrollando tanto la capa de servidor (Flask/SQLite) como la interfaz (HTML/CSS/JS) y sus pruebas unitarias.
- **Seguimiento:** Revisión periódica del avance y resolución de bloqueos mediante reuniones de seguimiento del equipo y actualización del estado de las tarjetas en GitHub Projects.

# Sprint 5
## Objetivo del sprint (Sprint Goal)
El objetivo de este Sprint va a ser continuar con la implementación de historias de usuario, centrándonos en la generación de un plan de estudio ahora que ya están otras funcionalidades que la complementan/apoyan, y acompañándolo con otras historias de usuarios como las diseñadas para la accesibilidad o personalización de la aplicación web.
## Sprint Planning
El Sprint backlog propuesto anteriormente fue elegido para cumplir el Sprint goal, intentando implementar estas funcionalidad usando TDD trabajando todo el equipo en ellas. Se ha elegido una mayor cantidad de historias de usuario en comparación a otros Sprints, pero estimamos que se podrán realizar todas gracias a la mayor familiaridad con el flujo de trabajo. También aplicaremos de mejor manera la metodología de "commit intensive" intentando subir al repositorio remoto los cambios que hagamos de forma mas frecuente.