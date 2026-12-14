# Sprint Reviews

Recopilación alineada con el [apartado 2.3 de la Memoria Final](Memoria%20Final.md#23-sprint-reviews). Las páginas de la wiki enlazadas conservan el registro de cada sprint.

## Sprint 1 - Diseño y Definición del Backlog. Historias de usuario.

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-1)

**Referencia de cierre reconstruida.** El historial de `main` al 02/10/2026 corresponde al commit [`6b052b8`](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/6b052b8). Las [issues #1–#20](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues?q=is%3Aissue+created%3A2026-09-18..2026-10-02) documentan el Product Backlog inicial.

* **Logros alcanzados:** Se cumplió el objetivo de planificación inicial del proyecto junto con la elaboración de Historias de usuario y un tablero de workflow. También se empezó a usar Github para el control de versiones y la documentación. Se consiguió en su totalidad las metas que se propusieron al principio del sprint .
* **Problemas encontrados:** Al ser la primera vez que se trabaja de este modo, el ritmo inicial fue lento y no se realizó desarrollo de código en este sprint. En concreto, fue difícil manejar las distintas funcionalidades que ofrece Github y a la hora de hacer las historias de usuario, hubo algunos problemas en cuanto a decidir si se estaba redactando realmente una historia de usuario, la existencia de algunas dependencias entre algunas de ellas, y que algunas contenían esencialmente la misma funcionalidad que otras o parte de ella. 
* **Próximos pasos:** ya se discutirá en el próximo Sprint planning, pero en el siguiente Sprint se quiere empezar ya a desarrollar el código de la aplicación web.

Una demostración y explicación mas detallada sobre lo logrado en este sprint:

### Product Backlog e Historias de Usuario (Issues)
Las Historias de Usuario fueron redactadas utilizando la plantilla estándar: *"Como [rol], quiero [acción], para [beneficio]"* y estructuradas según los criterios INVEST (Independientes, Negociables, Valiosas, Estimables, Pequeñas y Verificables). En ellas se incluye además:
* Título descriptivo y código de identificación.
* Criterios de aceptación iniciales.
* Priorización dentro del backlog.

Por ejemplo:  
"Como usuario, quiero añadir, editar y eliminar **asignaturas** para indicar qué materias tengo que estudiar."

**Valor:** Muy alto
**Estimación:** 1 día

#### Criterios de aceptación
- Se pueden añadir asignaturas.
- Se pueden editar asignaturas existentes.
- Se pueden eliminar asignaturas.

### Tablero de Flujo de Trabajo (Workflow)
Se habilitó la tabla de estado para la gestión del flujo de trabajo, permitiendo mover libremente las tareas e historias de usuario entre las distintas columnas según su estado de avance:
<img width="1221" height="688" alt="Tablero de GitHub Projects en el Sprint 1" src="https://github.com/user-attachments/assets/35c30d4c-e023-4ba5-adba-82e2171d5bc8" />

## Sprint 2 — Selección de tecnologías y diseño inicial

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

## Sprint 3 — Pruebas unitarias y nuevas funcionalidades

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-3)

**Referencia de cierre reconstruida.** El historial de `main` al 03/11/2026 corresponde al commit [`c3c8539`](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c3c8539).

* **Logros alcanzados:** se completaron tanto las historias de usuarios escogidas para el Sprint Backlog (HU01 y HU23) como las pruebas unitarias para front y backend. También se completó la documentación de los anteriores Sprint que hacía falta mejorar (el Sprint review y Sprint retrospective) y se comentó exhaustivamente cada parte de código para su mejor entendimiento entre en equipo, facilidad de saber la funcionalidad de cada parte en caso de error o querer hacer cambios, y mejor uso de la IA para ayudar a desarrollar el proyecto.  
* **Problemas encontrados:** primera vez trabajando con pruebas unitarias, lo que requirió investigación sobre cómo realizarlos y aplicarlos en nuestro código. La gran cantidad de estas pruebas hizo que no se pudiera avanzar demasiado en el desarrollo de más funcionalidades para la aplicación, y aunque esto se tuvo en cuenta durante el Sprint planning para elegir un Sprint backlog reducido, resultará en comenzar a trabajar en funcionalidades que creemos esenciales como el manejo de horarios en Sprints futuros.  
* **Próximos pasos:** como se dijo en el anterior apartado, se quiere empezar ya a implementar funcionalidades relacionadas con la creación de un horario y planificación de estudios sobre este. Después de lo hecho en este Sprint, se quiere seguir trabajando con el TDD, desarrollando pruebas antes si quiera de escribir el código de estas funciones.  

#### Tecnologías elegidas para las pruebas unitarias
Al haber cómo principales lenguajes python (para el backend) y javascript (para el frontend), hemos decidido, también siguiendo los enlaces propuesto por el profesor, usar para las pruebas unitest y jest respectivamente. Para las demás tecnología que manejan el frontend (css y HTML), hemos decidido que no es necesario hacer estas pruebas unitarias, pues se encargan de un apartado más gráfico y estilístico que se puede ver al usar la aplicación web.
El conjunto de test creados durante este Sprint junto con un documento que ayuda a su ejecución se encuentran en las siguientes partes del proyecto:
- `tests/test_app.py`: batería provisional de pruebas para el backend usando unitest.
- `tests/app.test.js`:batería provisional de pruebas para el frontend usando node y jest.
- `tests/README.md`: instrucciones de ejecución y limitaciones.

#### Proyecto visible tras este Sprint
Durante este Sprint se han implementado las historias de usuario HU01 y HU23 sobre la gestión de asignaturas. Ahora en la aplicación web hay una pestaña donde se pueden añadir, editar y eliminar asignaturas. Además cada asignatura tiene su propio espacio donde se podrá gestionar individualmente.  

 - Gestión de distintas asignaturas
<img width="768" height="700" alt="asignaturas" src="https://github.com/user-attachments/assets/47c745db-b048-4df7-9502-6e4b5c972ee5" />

 - Apartado individual por asignatura
<img width="768" height="750" alt="as" src="https://github.com/user-attachments/assets/040c12ab-e831-4f7c-bf61-3399a3f7cd39" />

## Sprint 4 — Gestión académica por asignatura, tareas, recordatorios y planificación horaria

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

## Sprint 5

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

## Cómo evolucionó el resultado de los sprints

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

## Sprint Final

> Balance documentado de la review del **último sprint del proyecto**. No consta un acta de aceptación del Product Owner.

* **Logros alcanzados:** se cerraron la búsqueda por título de To-Dos combinada con el filtro de estado (**HU27**) y el ajuste de las métricas de Inicio a dos columnas a 768 px (**HU41**). Los cambios se integraron en [`dbb464c`](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/dbb464c9c267b4e22e73d20352a8ed7e6fcfd97f), con **219 pruebas de Python y 171 de Jest** registradas para esa revisión. Inicio conserva el resumen del plan aunque se retiraron las tarjetas de módulos. Dejamos la aplicación preparada para evaluarse en local, ya que el equipo decidió aplazar el alojamiento público.
* **Problemas encontrados:** la búsqueda se había incorporado al alcance de HU27 antes de estar disponible en la aplicación, y el ajuste de HU41 requería comprobar el ancho intermedio de 768 px. También quedaron comprobaciones de las RTF por cerrar, diferenciadas en el [seguimiento de hallazgos](../rtf/Seguimiento.md).
* **Conclusión de la review:** el último sprint dejó cerrado el alcance del incremento, con la búsqueda de To-Dos, el ajuste de Inicio y un recorrido de evaluación en local. El [balance del Sprint Final](Cierre-del-Sprint-Final.md) separa las historias entregadas de las que quedaron fuera. Registrar las pruebas de la etiqueta y las verificaciones pendientes de las RTF forma parte del cierre de la entrega, no de otro sprint.
