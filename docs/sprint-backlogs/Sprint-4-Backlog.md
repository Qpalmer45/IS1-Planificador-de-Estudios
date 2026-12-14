# Sprint 4 — Sprint Backlog

[Memoria Final, apartado 2.7](../entrega-final/Memoria%20Final.md#27-sprint-backlog). Este documento conserva el compromiso y resultado históricos del sprint, no el estado actual de sus issues.

**Fuentes:** [catálogo vigente](../entrega-final/Historias-de-usuario.md) · [índice del Product Backlog](../scrum/Indice-backlog.md) · [Sprint 4 en la wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-4). Para las columnas y estados actuales del tablero consulta el [extracto público](../entrega-final/Extracto-del-tablero.md).



**Estimación:** días de esfuerzo orientativos (no puntos de historia). **Responsabilidad:** equipo de desarrollo; la asignación individual se registra en la issue correspondiente.  


> Las tablas separan el alcance seleccionado, su desglose y la comprobación prevista. Las evidencias de cierre se refieren a los artefactos disponibles, no a una certificación de que cada tarea se ejecutó exactamente en el día indicado.

## Datos y correspondencia con la Wiki
**Periodo:** 03/11/2026–17/11/2026 (dos semanas). **Estado:** Finalizado. [Sprint 4 en la Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-4).

La selección oficial de **seis HU** en la Wiki fue HU04, HU05, HU07, HU12, HU19 y HU26. La planificación dividió el trabajo en dos bloques: **gestión por asignatura** (HU04, HU12, HU19, HU26) y **planificación horaria** (HU05, HU07). El objetivo era desarrollar formularios y persistencia Flask/SQLite, frontend HTML/CSS/JS y pruebas.

La continuidad de **HU07 hacia Sprint 5** es expresa en la Wiki de Sprint 5: se encontraba pendiente del sprint anterior. Por ello, su presencia en este backlog es un **compromiso inicial del Sprint 4**, no prueba de entrega terminada en su cierre. La capacidad no se recalcula como si HU07 se hubiese completado dos veces.

## Objetivo del Sprint
Convertir las asignaturas en una agenda académica utilizable: registrar tareas, entregas y exámenes, guardar horario de clases y temario, y visualizar recordatorios y calendario semanal.

## Historias seleccionadas y estimación
| HU | Issue | Estimación | Alcance del incremento |
|---|---|---:|---|
| HU04 Actividades y exámenes | [#4](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/4) | 2 d | CRUD, fechas y vinculación opcional/obligatoria según tipo |
| HU05 Horario de clases | [#5](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/5) | 1 d | Franjas recurrentes y días no lectivos |
| HU12 Dificultad/prioridad | [#12](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/12) | 1 d | Parámetros por asignatura |
| HU19 Recordatorios | [#19](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/19) | 2 d | Próximos eventos y avisos |
| HU26 Temario | [#27](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/27) | 1 d | Gestión de temas dentro de materias |
| HU07 Calendario semanal | [#7](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/7) | 2 d | Vista de siete días; conectada con el motor HU06 |

**Suma orientativa de estimaciones:** 9 días-esfuerzo, con paralelización y dependencias. HU03 se consolida en HU04; HU09 en HU07; no contar esas fichas dos veces.

## Desglose operativo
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

## Seguimiento y decisiones de alcance
- **To Do:** esquema, validaciones de fecha y reglas de relación con asignaturas.
- **In Progress:** desarrollo de actividades y horarios; prioridad y temario pueden trabajarse en paralelo una vez HU01 está estable.
- **In Review:** probar fechas límite, solapamientos, aislamiento de usuarios y errores de formularios.
- **Completed:** únicamente elementos que cumplan criterios y se hayan incorporado al incremento.

El calendario **HU07** depende del motor HU06: se visualiza una **vista previa**, no un historial individual de sesiones guardadas en SQLite. El motor y HU13 no deben contarse como parte duplicada de este sprint si se completaron fuera de su selección.

## Riesgos y defectos relevantes
| Riesgo | Severidad | Respuesta |
|---|---|---|
| Introducir fechas pasadas | Alta | Test de ayer/hoy/mañana y validación backend |
| Solapar clases | Media | Comprobar intervalos y rechazar conflictos |
| Acceder a datos ajenos | Alta | Filtrar por `usuario_id` en servidor |
| Duplicar minutos del examen | Media | Examinar solo urgencia; objetivo de su asignatura |
| Vinculaciones huérfanas al borrar asignaturas | Alta | Revisar regla de integridad; riesgo registrado en RTF |

## Review y resultados
El [README](../../README.md) documenta como finalizadas HU04, HU05, HU12, HU19 y HU26; HU07 queda pendiente y se arrastra expresamente al Sprint 5 según la Wiki. Se conserva esa distinción: **no se atribuye automáticamente HU07 a la versión exacta de cierre**. Las revisiones del Grupo 4 y 5 identificaron discrepancias en documentación, pruebas y reglas de borrado que precisan seguimiento.

**DoD:** validación en servidor, funcionamiento de la pantalla, pruebas de datos ajenos y límites, código en main y documentación actualizada. **Transición a Sprint 5:** revisar trazabilidad y calidad, completar núcleo de planificación y priorizar deuda técnica.
