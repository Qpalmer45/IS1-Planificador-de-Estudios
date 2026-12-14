# Sprint 5 — Sprint Backlog

[Memoria Final, apartado 2.7](../entrega-final/Memoria%20Final.md#27-sprint-backlog). Este documento conserva el compromiso y resultado históricos del sprint, no el estado actual de sus issues.

**Fuentes:** [catálogo vigente](../entrega-final/Historias-de-usuario.md) · [índice del Product Backlog](../scrum/Indice-backlog.md) · [Sprint 5 en la wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-5). Para las columnas y estados actuales del tablero consulta el [extracto público](../entrega-final/Extracto-del-tablero.md).



**Periodo:** 17/11/2026–01/12/2026 · **Duración:** 2 semanas · **Estado:** Terminado  

## Sprint Goal
Continuar con las HU de la aplicación, priorizando la **generación del plan semanal de estudio**, posible después de haber implementado funciones de asignaturas, horarios y actividades. Añadir personalización, accesibilidad visual y juegos breves, junto con pruebas y correcciones de funcionalidades anteriores.

## Sprint Backlog acordado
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

## Desglose de tareas técnicas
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

## Plan de ejecución
1. Preparar HU13 y compatibilidad de datos para alimentar HU06.
2. Integrar restricciones del horario y actividades para generar planes válidos.
3. Completar HU07, arrastrada del Sprint 4, sin contarla dos veces.
4. Paralelizar personalización y minijuegos en bloques diferenciados, con pruebas.
5. Hacer integración y regresión, documentar cambios y comprobar las HU comprometidas.

### Seguimiento Scrum
| Fase | Contenido | Control |
|---|---|---|
| To Do | Selección de 10 historias y desglose | Prioridad y dependencias visibles |
| In Progress | HU13/HU06/HU07 primero; otros bloques en paralelo | Commits frecuentes, avances compartidos |
| In Review | Tests, interfaz y consistencia entre módulos | Revisión de resultados y errores |
| Completed | Historias cuya aceptación se haya contrastado | Código y documentación enlazados |

La planificación de la Wiki señala mayor número de historias gracias a la experiencia adquirida y un esfuerzo por aplicar **TDD** y realizar commits más frecuentes (*commit intensive*). No se atribuye aquí a una persona concreta una tarea sin un registro de responsabilidad.

## Sprint Review y alcance alcanzado
Según la Wiki, el sprint logró implementar el núcleo de generación y visualización del plan semanal y varias historias de personalización y juegos, con pruebas y ajustes a funcionalidades anteriores. También se trabajó en documentación y resolución de problemas de HU y RTF.

- HU06/HU07: bloqueo visual de horarios, reparto según objetivos y circunstancias, déficit horario y vista semanal.
- HU02: disponibilidad recurrente por día pendiente. Los bloqueos disponibles son por fecha.
- HU12/HU13: objetivos semanales, dificultad y prioridad integrados en el reparto.
- HU16: preferencias de aprendizaje y personalización de perfil/avatar.
- HU40/HU41: tema visual y aprovechamiento del espacio.
- HU44–HU47: minijuegos incluidos en el alcance del sprint.

**Limitaciones a registrar:** el plan permanece como vista previa en `localStorage`; no se gestionan sesiones individuales persistentes en SQLite (HU10/HU14/HU15). La API externa de ajedrez puede fallar; existe fallback. El [índice del backlog](../scrum/Indice-backlog.md), cuya foto es del 25/11, precede al cierre de Sprint 5 y contiene estados que deben revisarse frente a las fichas/Issues actuales.

## Riesgos y control de calidad
| Riesgo | Medida |
|---|---|
| Objetivos superiores al tiempo disponible | Mostrar déficit, no inventar sesiones |
| Solapamientos horarios | Probar clases, bloqueos y descansos |
| Dependencia de API externa | Fallback o aviso controlado |
| Muchas HU para dos semanas | Integración temprana, prioridad del motor y commits pequeños |
| Estados de HU contradictorios | Contrastar issues, fichas y pruebas |
| RTF con defectos pendientes | Registrar hallazgo, cambio y evidencia sin cerrar por anticipado |

## Definición de terminado y cierre
La verificación debe incluir criterios de aceptación, pruebas reproducibles, integración y documentación. La página de la Wiki declara **Sprint 5 terminado**; ese estado del sprint no equivale por sí solo a cerrar todas las incidencias o a afirmar que HU10/HU14/HU15 estén implementadas.

**Próximos pasos:** normalizar estados de Issues, corregir hallazgos de RTF y priorizar persistencia de sesiones, disponibilidad recurrente detallada y accesibilidad.
