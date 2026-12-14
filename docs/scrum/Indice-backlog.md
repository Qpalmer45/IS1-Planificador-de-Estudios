# Índice único del Product Backlog

El 14/12/2026 se contrastaron las 48 historias con las issues y el [tablero privado](https://github.com/users/Qpalmer45/projects/2). Las 18 abiertas están en Product backlog. En Done hay 21 terminadas y 9 absorbidas. Los cierres por absorción no acreditan una implementación independiente.

- **Estado en GitHub:** se distingue el cierre como completada del cierre por duplicidad. HU28 y HU29 se cerraron como completadas porque su funcionalidad se entregó en HU27.
- **Estado en docs:** el que declara `docs/entrega-final/Historias-de-usuario.md` en su ficha.
- **Valor y estimación:** copiados de `docs/entrega-final/Historias-de-usuario.md`; no se han modificado.
- **Prioridad:** se conserva la de la ficha o la indicada expresamente en la issue. «Sin definir» significa que no consta un nivel de ejecución. El valor, la posición en una lista y el sprint de entrega no determinan por sí solos esa prioridad.
- **Sprint:** selección documentada en los [backlogs de los sprints](../sprint-backlogs/). «Sin asignar» indica que no consta selección formal. En HU11 y HU28 se distingue el momento de implementación de la planificación.
- **Dependencias:** propuesta funcional de la auditoría (no son relaciones `blocked_by` de GitHub). `SP` = sesiones planificadas persistentes; `TR` = registro de tiempo real; `AF` = amistades y consentimiento. Son tareas propuestas, no HU creadas.
- El identificador HU y el número de issue son distintos (p. ej. HU21 es #22, HU27 es #29, HU28 es #36).

| HU | Issue | Título | Estado en GitHub | Estado en docs | Valor | Prioridad | Estimación | Sprint | Dependencias | Discrepancia |
|---|---|---|---|---|---|---|---|---|---|---|
| HU01 | [#1](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/1) | Gestión de asignaturas | Cerrada (completed) | Terminada | Muy alto | Máxima | 1 día | Sprint 2–3 | — | |
| HU02 | [#2](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/2) | Disponibilidad semanal | Abierta | Preparada | Muy alto | Alta | 1 día | Sin asignar | HU05, HU06 (integración) | Disponibilidad recurrente por día pendiente. |
| HU03 | [#3](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/3) | Registro de exámenes | Cerrada (duplicada) | Absorbida | — | — | — | — | Absorbida por [HU04 (#4)](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/4) | |
| HU04 | [#4](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/4) | Gestión de tareas, entregas y exámenes | Cerrada (completed) | Terminada | Muy alto | Alta | 2 días | Sprint 4 | HU01 (exámenes) | |
| HU05 | [#5](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/5) | Horario de clases | Cerrada (completed) | Terminada | Muy alto | Alta | 1 día | Sprint 4 | HU01 | |
| HU06 | [#6](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/6) | Generación automática del plan de estudio | Cerrada (completed) | Terminada | Muy alto | Máxima | 3 días | Sprint 5 | Para producir sesiones: HU01 o tareas y entregas planificables de HU04. Opcionales: HU05, HU11, HU12, HU13 y HU16. HU02 sigue pendiente | |
| HU07 | [#7](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/7) | Calendario semanal | Cerrada (completed) | Terminada | Muy alto | Máxima | 2 días | Sprint 4–5 | HU06 (sesiones) | |
| HU08 | [#8](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/8) | Priorización automática | Cerrada (duplicada) | Absorbida | — | — | — | — | Absorbida por [HU06 (#6)](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/6) | |
| HU09 | [#9](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/9) | Horas de inicio y fin de las sesiones | Cerrada (duplicada) | Absorbida | — | — | — | — | Absorbida por HU07 | |
| HU10 | [#10](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/10) | Edición manual de sesiones | Abierta | Propuesta | Alto | Media-alta | 2 días | Sin asignar | SP, HU06, HU07 | |
| HU11 | [#11](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/11) | Descansos entre sesiones | Cerrada (completed) | Terminada | Alto | Sin definir | 1 día | Sin asignar | HU06 (consumo) | Implementada con HU06 en el Sprint 5. |
| HU12 | [#12](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/12) | Dificultad y prioridad de asignaturas | Cerrada (completed) | Terminada | Alto | Sin definir | 1 día | Sprint 4 | HU01; HU04 | |
| HU13 | [#13](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/13) | Horas deseadas por asignatura | Cerrada (completed) | Terminada | Muy alto | Sin definir | 1 día | Sprint 5 | HU01; HU06 (consumo) | |
| HU14 | [#14](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/14) | Sesiones completadas y estado de seguimiento | Abierta | Propuesta | Medio | Media | 1,5 días | Sin asignar | SP, HU06 | |
| HU15 | [#15](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/15) | Replanificación de sesiones pendientes | Abierta | Propuesta | Medio | Media | 2 días | Sin asignar | HU06, HU14, SP | |
| HU16 | [#16](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/16) | Perfil y preferencias de aprendizaje | Cerrada (completed) | Terminada | Medio | Media-baja | 2 días | Sprint 5 | HU06 (preferencias) | |
| HU17 | [#17](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/17) | Importación del horario mediante imagen | Abierta | Propuesta | Bajo | Baja | 3 días | Sin asignar | HU05; HU01 | |
| HU18 | [#18](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/18) | Estadísticas y seguimiento del estudio | Abierta | Propuesta | Medio | Media | 3 días | Sin asignar | HU14, SP, HU01, HU06 | |
| HU19 | [#19](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/19) | Recordatorios | Cerrada (completed) | Terminada | Bajo-medio | Sin definir | 2 días | Sprint 4 | HU04 (tareas, entregas y exámenes) | |
| HU20 | [#20](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/20) | Registro de usuario | Cerrada (completed) | Terminada | Alto (base transversal) | Sin definir | 2 días | Sprint 2 | — | |
| HU21 | [#22](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/22) | Inicio de sesión | Cerrada (completed) | Terminada | Alto (base transversal) | Sin definir | 1 día | Sprint 2 | HU20 | |
| HU22 | [#23](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/23) | Horas estudiadas semanalmente | Cerrada (duplicada) | Absorbida | — | — | — | — | Absorbida por [HU18 (#18)](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/18) | |
| HU23 | [#24](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/24) | Apartado individual por asignatura | Cerrada (completed) | Terminada | Alto | Sin definir | 1 día | Sprint 2–3 | HU01 | |
| HU24 | [#25](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/25) | Seguimiento de sesiones de estudio | Cerrada (duplicada) | Absorbida | — | — | — | — | Absorbida por [HU18 (#18)](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/18) | |
| HU25 | [#26](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/26) | Asignaturas estudiadas semanalmente | Cerrada (duplicada) | Absorbida | — | — | — | — | Absorbida por [HU18 (#18)](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/18) | |
| HU26 | [#27](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/27) | Gestión del temario por asignatura | Cerrada (completed) | Terminada | Alto | Sin definir | 1 día | Sprint 4 | HU01, HU23 | |
| HU27 | [#29](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/29) | Lista de To-Dos | Cerrada (completed) | Terminada | Medio | Sin definir | 3 días | Sprint 2 | — | Lista en el Sprint 2 y búsqueda en el Sprint Final. |
| HU28 | [#36](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/36) | Filtrar To-Dos por estado | Cerrada (completed) | Absorbida por HU27 | Medio | Integrada en HU27 | Incluida en HU27 | Sin asignar | HU27 | Filtro implementado el 03/11. |
| HU29 | [#37](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/37) | Buscar To-Dos por título | Cerrada (completed) | Absorbida por HU27 | Medio | Integrada en HU27 | Incluida en HU27 | Sin asignar | HU27 | Búsqueda completada en el Sprint Final. |
| HU30 | [#38](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/38) | Navegación completa mediante teclado | Abierta | Preparada | Alto | Alta | 2 días | Sin asignar | Vistas a cubrir | |
| HU31 | [#39](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/39) | Etiquetas accesibles para lectores de pantalla | Abierta | Preparada | Alto | Alta | 2 días | Sin asignar | Vistas a cubrir | |
| HU32 | [#40](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/40) | Modo de alto contraste | Abierta | Preparada | Medio | Media | 1 día | Sin asignar | HU40 | |
| HU33 | [#41](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/41) | Adaptación a texto ampliado | Abierta | Preparada | Medio | Media | 2 días | Sin asignar | Vistas a cubrir (HU07) | |
| HU34 | [#42](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/42) | Preferencia de movimiento reducido | Abierta | Preparada | Medio | Media | 1 día | Sin asignar | Animaciones existentes | |
| HU35 | [#43](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/43) | Errores de formularios comprensibles y accesibles | Abierta | Preparada | Alto | Alta | 2 días | Sin asignar | HU01, HU04, HU20, HU21 | |
| HU36 | [#44](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/44) | Exportación del calendario a archivo ICS | Abierta | Preparada | Medio | Media | 2 días | Sin asignar | HU06; SP si exporta historial | |
| HU37 | [#45](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/45) | Exportación de datos personales | Abierta | Preparada | Medio | Media | 2 días | Sin asignar | HU01, HU04, HU05, HU27 y sesiones disponibles | |
| HU38 | [#46](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/46) | Deshacer eliminación de una tarea rápida | Abierta | Preparada | Medio | Media-baja | 2 días | Sin asignar | HU27 | |
| HU39 | [#47](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/47) | Confirmación antes de descartar cambios | Abierta | Preparada | Medio | Media-baja | 1 día | Sin asignar | HU01, HU04, HU05 | |
| HU40 | [#50](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/50) | Elegir entre modo claro y oscuro | Cerrada (completed) | Terminada | Medio | Media | 1 día | Sprint 5 | — | |
| HU41 | [#51](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/51) | Aprovechar el ancho disponible del panel principal | Cerrada (completed) | Terminada | Medio-alto | Media-alta | 0,5 días | Sprint 5 | HU40 | Dos columnas a 768 px verificadas en claro y oscuro. |
| HU42 | [#52](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/52) | Generar y visualizar el horario semanal de estudio automático | Cerrada (duplicada) | Absorbida | — | — | — | — | Absorbida por HU06, HU07 (incluye HU09) y HU11 | |
| HU43 | [#53](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/53) | Recuperación segura de contraseña | Abierta | Preparada | Alto | Alta | 3 días | Sin asignar | HU20, HU21 | |
| HU44 | [#54](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/54) | Resolver retos diarios de ajedrez para activar la mente | Cerrada (completed) | Terminada | Bajo-medio | Sin definir | 2 días | Sprint 5 | Cuenta (progreso por usuario) | |
| HU45 | [#56](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/56) | Resolver reto diario de Sudoku | Cerrada (completed) | Terminada | Bajo | Sin definir | 1,5 días | Sprint 5 | Cuenta del usuario para guardar el progreso |  |
| HU46 | [#57](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/57) | Jugar partida de 2048 en descansos | Cerrada (completed) | Terminada | Bajo | Sin definir | 1 día | Sprint 5 | Cuenta del usuario para guardar el progreso | |
| HU47 | [#58](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/58) | Jugar reto de memoria secuencial (Simon) | Cerrada (completed) | Terminada | Bajo | Sin definir | 1 día | Sprint 5 | Cuenta del usuario para guardar el récord |  |
| HU48 | [#55](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/55) | Ranking privado de horas reales de estudio con amigos | Abierta | Propuesta | Bajo-medio | Baja | 5 días | Sin asignar | TR, AF | |

## Evolución del Product Backlog

Resumen del [apartado 2.6 de la Memoria Final](../entrega-final/Memoria%20Final.md#26-product-backlog). Las fechas se refieren a las issues y a las fichas; no se confunde la historia absorbida con una funcionalidad independiente.

### Cuándo entró cada historia

| Fecha | Historias | Por qué entraron |
| --- | --- | --- |
| 30 sep. (Sprint 1) | HU01 a HU20 | Primera definición del producto: asignaturas, exámenes, tareas, disponibilidad, generación del plan, seguimiento y cuentas de usuario. |
| 6 oct. (Sprint 2) | HU21 a HU27 | Separamos el inicio de sesión del registro, que estaban juntos en HU20. Añadimos el apartado de cada asignatura, el temario, la lista de To-Dos y tres historias de estadísticas. |
| 2 nov. (Sprint 3) | HU28 y HU29 | Con la lista de To-Dos ya en uso, echamos en falta filtrarla y buscar en ella. |
| 10 nov. (Sprint 4) | HU30 a HU39 | Hasta entonces no había ninguna historia de accesibilidad. Entraron seis, junto con la exportación de datos y dos mejoras para no perder cambios por error. |
| 21 y 22 nov. (Sprint 5) | HU40 a HU44 | Surgieron al usar la aplicación: modo oscuro, aprovechar el ancho de la pantalla, recuperar la contraseña y el reto de ajedrez para los descansos. |
| 23 y 24 nov. (Sprint 5) | HU45 a HU48 | Sudoku, 2048 y Simon completaron los juegos para los descansos. HU48, el ranking entre amigos, entró como propuesta. |

### Qué historias cambiaron y por qué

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

## Revisión de estados (G4-G-02)

- HU16 coincide como terminada en la ficha y en la issue #16.
- HU46 cerrada tras verificar tablero y controles en móvil, tableta y escritorio.

## Decisión de alcance de la entrega final

El equipo mantiene en la entrega los minijuegos y la personalización ya integrados. Los minijuegos se incorporaron como una opción de ocio breve durante las pausas de estudio, con la intención de ofrecer una actividad ligera antes de retomar el trabajo. La personalización permite adaptar la interfaz a las preferencias del usuario.

Al revisar el alcance para el cierre, el equipo consideró que HU10 (editar sesiones), HU14 (marcar sesiones como completadas) y HU15 (replanificar sesiones pendientes) requerían cambios más amplios. Editar y hacer seguimiento entre semanas exige guardar las sesiones y sus estados. Además, la replanificación de HU15 depende del seguimiento de HU14 y debe respetar las restricciones del plan original. Por eso las tres historias quedan en el Product Backlog para un incremento posterior. En este cierre se priorizan la estabilidad del planificador semanal y la comprobación de las correcciones de las RTF.

Esta justificación se documenta durante el cierre y recoge la valoración actual del equipo.

## Issues que no son historias

- #31 — [Aviso] Importante que lean esto(no necesariamente para mañana) para acomodar contradicciones con las historias de usuarios (abierta)
- #32 — [Bug][Backend] Impedir editar tareas de otro usuario (cerrada)
- #33 — [Bug][Backend] Impedir eliminar tareas de otro usuario (cerrada)
- #34 — [Bug][Backend] Devolver 404 al actualizar una tarea inexistente (cerrada el 08/12/2026)
- #35 — [Bug][Backend] Validar que el campo completada sea booleano (cerrada el 08/12/2026)
- #48 — [Bug][HU04] Se permiten fechas límite anteriores al día actual al crear o editar tareas (cerrada)
- #49 — el clanedario se ve muy feo (abierta)
