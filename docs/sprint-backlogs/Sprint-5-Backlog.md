# Sprint 5 — Sprint Backlog
**Proyecto:** Planificador de Estudios · IS1, UCM · **Equipo:** Grupo 6  
**Repositorio:** [main](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios) · **Tablero:** To Do → In Progress → In Review → Completed  
**Estimación:** días de esfuerzo orientativos (no puntos de historia). **Responsabilidad:** equipo de desarrollo; la asignación individual se registra en la issue correspondiente.  
**Fuentes de control:** [Historias de usuario](../Historias-de-usuario.md), [índice de backlog](../Indice-backlog.md), [README](../../README.md) y [GitHub Issues](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues).  

> Las tablas separan el alcance seleccionado, su desglose y la comprobación prevista. Las evidencias de cierre se refieren a los artefactos disponibles, no a una certificación de que cada tarea se ejecutó exactamente en el día indicado.

## Objetivo del Sprint
Consolidar el planificador semanal y la calidad de la entrega: revisar el motor, cerrar incoherencias entre Historias de Usuario/Issues/Wiki, atender hallazgos de RTF y preparar una demostración estable del incremento.

## Selección de trabajo y prioridades
En el índice del backlog revisado el 25/11, Sprint 5 aún no tenía historias formalmente comprometidas. Por ello, este documento presenta **un plan de trabajo para este incremento**, no una afirmación de que todas sus tareas estén terminadas.

| Prioridad | Elemento | Issue / fuente | Estimación | Criterio de salida |
|---|---|---|---:|---|
| P0 | Asegurar el motor HU06 y su visualización HU07 | [#6](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/6), [#7](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/7) | 3 d + 2 d (fichas originales) | Plan de 7 días respeta horario, descansos y objetivos |
| P0 | Estabilizar API y regresión de HU04/HU05 | [#4](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/4), [#5](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/5) | 1 d técnico | Casos límite y pertenencia verificados |
| P0 | Resolver fallos graves de RTF | [Acta Grupo 4](../Acta_RTF_Planificador_de_Estudios_Grupo-4.md), [Acta Grupo 5](../Acta_RTF_Planificador_de_Estudios_Grupo-5.md) | 2 d técnico | Evidencia de corrección y verificación |
| P1 | Conciliar estados, duplicidades y dependencias de HU | [Índice backlog](../Indice-backlog.md) | 1 d técnico | Issue, ficha y documentación compatibles |
| P1 | Calidad de pruebas y documentación | [tests](../../tests/), [manual técnico](../tecnica/README.md) | 1,5 d técnico | Suites ejecutables y rutas/esquema documentados |
| P2 | Mejoras de presentación y extras | [HU40 #50](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/50), [HU44 #54](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/54) | Ver fichas | No desplazar requisitos críticos |

**Capacidad:** estimaciones orientativas sujetas a la selección del Product Owner; no se suman como compromiso firme las estimaciones originales de HU06/HU07 si ya estaban implementadas. La selección final debe caber en la capacidad real del equipo.

## Tareas desglosadas
| ID | Acción | Dependencias | Estado/documento de verificación |
|---|---|---|---|
| S5-01 | Revisar casos límite del algoritmo de reparto y descansos | HU06, HU11, HU13 | `tests/test_planificador.py`, `tests/test_objetivos_semanales.py` |
| S5-02 | Revisar vista previa de calendario y estado vacío | HU07 | `tests/plan.test.js` |
| S5-03 | Revisar persistencia local del plan y separación por cuenta | S5-01/S5-02 | `static/plan.js` + prueba de navegación |
| S5-04 | Comprobar integridad al borrar asignaturas | HU01/HU04 | Prueba de referencias de exámenes y tareas |
| S5-05 | Comprobar seguridad de sesión y desactivar `debug` para despliegue | HU20/HU21 | Configuración segura; no publicar clave |
| S5-06 | Incluir suites completas en comandos de regresión | Backend/JS | `tests/README.md`, `package.json` |
| S5-07 | Conciliar HU02, HU11, HU16 y HU45–HU47 entre fuentes | Issues + docs | `docs/Indice-backlog.md` |
| S5-08 | Revisar duplicadas: HU03→HU04, HU08→HU06, HU09→HU07, HU22/24/25→HU18 | Product Backlog | Sin doble contabilización |
| S5-09 | Actualizar trazabilidad y RTF: hallazgo, corrección, test y estado | Actas RTF | Enlaces verificables |
| S5-10 | Comprobar demo y registrar limitaciones de alcance | Toda la app | README y guías coherentes |

## Seguimiento de Sprint
| Fase | Trabajo | Condición de avance |
|---|---|---|
| To Do | Priorizar hallazgos graves, revisar capacidad y riesgos | Alcance aprobado |
| In Progress | Pruebas HU06/HU07, seguridad, correcciones de integridad | Cambios comprobables |
| In Review | Contrastar regresión y requisitos con código y docs | Evidencia enlazada |
| Completed | Cerrar solo lo validado | Prueba y documentación coinciden |

## Alcance no comprometido
- HU10 edición individual, HU14 registro de sesiones y HU15 replanificación siguen requiriendo **sesiones persistentes en SQLite**. No deben darse por completadas por mostrar una vista previa.
- HU02 define disponibilidad recurrente por día; el selector global existente no demuestra todos sus criterios.
- HU18 estadísticas reales depende de seguimiento persistido, no solo de mostrar sesiones previstas.
- La existencia de minijuegos (HU44–HU47) no implica que sustituyan las funciones nucleares ni que todas sus pruebas estén cerradas.

## Riesgos, DoD y evidencia de revisión
1. **Datos:** comprobar migraciones y copias de seguridad; evitar referencias huérfanas.
2. **Seguridad:** secreto de sesión no fijo, depuración desactivada, permisos por usuario.
3. **Pruebas:** no confundir recuentos de ejecuciones distintas; asociar resultados a commit y fecha.
4. **Gestión:** conservar estados de Issues y ficha sincronizados; evitar cerrar por apariencia visual.
5. **Calidad:** registro de aceptación por criterio y evidencia, más revisión de otro integrante cuando proceda.

**Resultado exigido para cerrar Sprint 5:** demo reproducible + incidencias críticas resueltas o explícitamente pendientes + resultados de pruebas rastreables + estado real de HU alineado. El [acta RTF Grupo 4](../Acta_RTF_Planificador_de_Estudios_Grupo-4.md) señala correcciones por verificar; este backlog no anticipa su cierre.

**Siguiente incremento recomendado:** persistencia de sesiones (base de HU10, HU14, HU15, HU18), disponibilidad diaria HU02 y mejoras de accesibilidad y seguridad, sujetos a priorización.
