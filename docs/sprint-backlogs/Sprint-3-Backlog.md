# Sprint 3 — Sprint Backlog
**Proyecto:** Planificador de Estudios · IS1, UCM · **Equipo:** Grupo 6  
**Repositorio:** [main](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios) · **Tablero:** To Do → In Progress → In Review → Completed  
**Estimación:** días de esfuerzo orientativos (no puntos de historia). **Responsabilidad:** equipo de desarrollo; la asignación individual se registra en la issue correspondiente.  
**Fuentes de control:** [Historias de usuario](../Historias-de-usuario.md), [índice de backlog](../Indice-backlog.md), [README](../../README.md) y [GitHub Issues](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues).  

> Las tablas separan el alcance seleccionado, su desglose y la comprobación prevista. Las evidencias de cierre se refieren a los artefactos disponibles, no a una certificación de que cada tarea se ejecutó exactamente en el día indicado.

## Objetivo del Sprint
Pasar de una aplicación de cuentas y To-Dos a un planificador con asignaturas propias y apartados individuales; añadir pruebas de regresión para estabilizar las funcionalidades previas.

## Historias de usuario
| HU | Issue | Valor / estimación | Resultado esperado |
|---|---|---|---|
| HU01 Gestión de asignaturas | [#1](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/1) | Muy alto · 1 d | Alta, edición, borrado y listado por cuenta |
| HU23 Apartado individual | [#24](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/24) | Alto · 1 d | Navegación y detalle separado de la materia |
| Calidad transversal | [tests/](../../tests/) | Esfuerzo técnico | Suites de backend `unittest` y frontend Jest/jsdom |

**Esfuerzo de HU seleccionadas:** 2 días-esfuerzo; pruebas, integración y documentación se planifican como tareas adicionales.

## Tareas del equipo
| ID | Actividad | Dependencia | Evidencia de aceptación |
|---|---|---|---|
| S3-01 | Revisar esquema de asignaturas: id, propietario, nombre | HU20/HU21 | Datos ligados a cuenta |
| S3-02 | Programar endpoints CRUD de asignaturas | S3-01 | Crear, listar, editar y borrar válidos |
| S3-03 | Construir formulario y lista de asignaturas | S3-02 | Acciones disponibles sin recargar innecesariamente |
| S3-04 | Crear la vista individual y navegación | S3-02/S3-03 | Solo muestra la asignatura seleccionada |
| S3-05 | Validar nombres, IDs ausentes y acceso de otra cuenta | S3-02 | Respuestas de error coherentes |
| S3-06 | Escribir tests de backend para auth, To-Dos y asignaturas | S3-01 a S3-05 | `python -m unittest discover -s tests -p "test_*.py" -v` |
| S3-07 | Incorporar pruebas de DOM y acciones en JavaScript | S3-03/S3-04 | Jest + jsdom sobre frontend |
| S3-08 | Ejecutar regresión y documentar incidencias | S3-06/S3-07 | Fallos anotados y solución contrastada |
| S3-09 | Completar criterios, documentación y revisión | Todos | Fichas y rutas actualizadas |

## Plan de ejecución
- **Inicio:** revisar el incremento del Sprint 2 y aislar la base de datos de pruebas para no modificar datos reales.
- **Primera integración:** persistencia por cuenta y endpoints de asignaturas.
- **Segunda integración:** apartado individual, navegación y controles de error.
- **Validación:** ejecutar la batería completa y probar independencia entre dos usuarios.
- **Cierre:** entregar HU01 y HU23 junto con las suites de regresión reproducibles.

## Casos de prueba importantes
| Caso | Entrada | Resultado esperado |
|---|---|---|
| Alta correcta | Cuenta autenticada, asignatura válida | Se guarda y aparece en su lista |
| Modificación | ID propio y nuevo nombre | Dato actualizado |
| Borrado | ID propio | Deja de mostrarse |
| Permiso | ID de asignatura ajena | No acceder ni modificar |
| ID inexistente | Consulta/edición/borrado | Error controlado |
| Regresión | Login y To-Dos del Sprint 2 | Siguen funcionando |

## Riesgos y controles
Riesgo de regresión al ampliar la API (ejecutar toda la batería), riesgo de acceso cruzado a datos (validar propietario en servidor), riesgo de pruebas que modifiquen `todos.db` (usar base temporal), y de interfaces inconsistentes (revisión conjunta de formularios).

## Review, DoD y continuidad
**Incremento:** gestión y detalle de asignaturas, con tests básicos de backend y frontend, tal como documenta el [README](../../README.md). Criterios DoD: integración en `main`, aislamiento de usuario, errores controlados y pruebas con resultados consultables.

**Próximo sprint:** usar asignaturas como referencia de tareas académicas, horario y temario; conectar objetivos de dificultad y prioridad y añadir recordatorios.
