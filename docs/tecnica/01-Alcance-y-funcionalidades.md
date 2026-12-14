# Alcance y funcionalidades de la aplicación

Este documento recoge el alcance funcional de StudyPlan y su relación con las historias de usuario del [Product Backlog](../scrum/Indice-backlog.md). Distingue las funcionalidades implementadas, las parcialmente desarrolladas y aquellas que permanecen pendientes.

Durante los sprints, el equipo fue concretando las necesidades del producto mediante las historias de usuario, sus criterios de aceptación y las decisiones tomadas en los eventos de Scrum. El Product Backlog es la referencia para organizar y priorizar el trabajo. Este documento resume las funcionalidades y los criterios de calidad de la entrega final descrita en la [Memoria Final](../entrega-final/Memoria%20Final.md). El cierre distingue 21 historias terminadas, nueve absorbidas y 18 abiertas.

## 1. Objetivo del producto

StudyPlan ayuda al estudiante a distribuir su tiempo de estudio a lo largo de la semana a partir de sus asignaturas, clases, exámenes, entregas y disponibilidad.

## 2. Usuarios y funcionamiento general

El usuario principal es un estudiante que necesita organizar su tiempo de estudio. Cada cuenta debe mantener sus datos separados de los de otros estudiantes. La aplicación se usa desde un navegador y el servidor guarda la información en SQLite.

Recorrido disponible: crear una cuenta → añadir asignaturas, temas, clases, tareas y exámenes → configurar la franja diaria y generar una vista previa del plan semanal → consultar recordatorios. También hay To-Dos rápidos, bloqueos puntuales del plan, escudos deportivos y un reto diario de ajedrez.

## 3. Funcionalidades y relación con el Product Backlog

| Historias de usuario | Funcionalidad | Situación |
|---|---|---|
| HU20 | Registrar una cuenta con correo y contraseña | Implementada |
| HU21 | Iniciar y cerrar sesión y consultar la cuenta activa | Implementada |
| HU27 (incluye HU28 y HU29) | Crear, consultar, editar, completar, borrar, buscar y filtrar To-Dos rápidos | Implementada. La búsqueda parcial por título admite mayúsculas y minúsculas y se combina con el filtro de estado. |
| HU01, HU23 | Crear, listar, consultar, renombrar y eliminar asignaturas propias | Implementada |
| HU02, HU05, HU06 | Configurar la disponibilidad de estudio y los días no lectivos | Parcial. El generador permite una franja general y respeta los días no lectivos. Falta guardar franjas recurrentes distintas para cada día de la semana (HU02). |
| HU05 | Registrar clases y reservar esos intervalos en el horario | Implementada |
| HU04 (incluye HU03) | Registrar tareas, entregas y exámenes con sus fechas | Implementada. Las tareas y entregas tienen una estimación de tiempo. Cada examen se asocia a una asignatura. |
| HU06, HU07 (incluye HU09) | Generar y mostrar sesiones de una semana | Implementada como vista previa. Las sesiones no se guardan en SQLite. |
| HU06 (incluye HU08), HU12, HU13 | Repartir el tiempo según los plazos, la dificultad, la prioridad y los objetivos semanales | Implementada |
| HU11 | Configurar descansos y regenerar el plan | Implementada |
| HU10 | Editar sesiones individuales | Pendiente |
| HU14, HU15 | Marcar sesiones realizadas y replanificar las pendientes | Pendiente. Requiere conservar cada sesión y su estado. |
| HU18 (incluye HU22, HU24 y HU25) | Consultar estadísticas del tiempo realmente estudiado | Pendiente. El panel muestra métricas de planificación, pero todavía no hay un historial de sesiones realizadas. |
| HU26 | Gestionar el temario de cada asignatura | Implementada |
| HU12, HU13 | Configurar dificultad, prioridad y objetivo semanal por asignatura | Implementada |
| HU16 | Elegir la duración preferida de las sesiones y la franja de concentración | Implementada |
| HU17 | Importar horarios desde una imagen | Pendiente |
| HU19 | Configurar recordatorios de entregas y exámenes | Implementada |
| HU40, HU41 | Elegir el tema y consultar las métricas de Inicio en distintos anchos | Implementadas. Inicio mantiene métricas y resumen del plan; el catálogo de tarjetas de módulos se retiró. |
| HU44 a HU47 | Retos de ajedrez, Sudoku, 2048 y Simon | Implementadas. El ajedrez tiene posiciones locales de reserva si no responde el proveedor. |

El [catálogo de historias de usuario](../entrega-final/Historias-de-usuario.md) recoge las descripciones, el valor, las estimaciones y los criterios de aceptación. El [análisis INVEST](../scrum/Analisis-INVEST-Historias-de-Usuario.md) explica las decisiones de refinamiento.

<a id="4-requisitos-no-funcionales-que-debemos-cuidar"></a>

## 4. Criterios de calidad del producto

- **Privacidad:** los datos privados se consultan y modifican usando la identidad de la sesión; ninguna petición debe permitir trabajar con datos ajenos.
- **Seguridad de contraseñas:** no almacenar contraseñas en texto plano, sino su hash.
- **Persistencia:** la información debe seguir estando después de reiniciar la aplicación.
- **Validación:** los datos erróneos deben producir respuestas claras, no excepciones sin controlar.
- **Facilidad de uso:** formularios comprensibles y mensajes que ayuden a corregir un error.
- **Mantenibilidad:** nombres claros, documentación coherente con el código y pruebas para la lógica importante.

### Verificación de los criterios de calidad

| ID | Criterio de calidad | Umbral de aceptación | Comprobación |
|---|---|---|---|
| CQ01 | Privacidad | Cero lecturas o modificaciones de datos ajenos en los casos de aislamiento entre cuentas. | Ejecutar las pruebas con dos cuentas y comprobar los datos de ambas. |
| CQ02 | Seguridad de contraseñas | El 100 % de las cuentas de prueba creadas por registro guarda un hash de la contraseña. | Revisar en SQLite los registros de cuentas ficticias y validar cada hash con su contraseña de prueba. |
| CQ03 | Persistencia | Se conservan todos los datos guardados en el caso de prueba. | Comparar asignaturas, tareas y preferencias antes y después de cerrar sesión, reiniciar la aplicación y volver a entrar. |
| CQ04 | Validación | Cero respuestas HTTP 500 en los casos de entrada inválida de las pruebas. | Revisar los códigos de respuesta y los mensajes de error de esos casos. |
| CQ05 | Usabilidad | Cero solapamientos o desbordamientos horizontales en el panel principal a 375, 430, 768, 1366 y 1920 px. | Revisar cada anchura en modo claro y oscuro. |
| CQ06 | Mantenibilidad | Cero fallos en las pruebas automatizadas y al menos un 90 % de cobertura de sentencias de Python. | Ejecutar Python y Jest y medir la cobertura de Python sobre la misma versión. |

Estos umbrales se fijan en el refinamiento final del 14/12/2026. Para acreditar su cumplimiento se debe identificar la versión comprobada en el [registro de pruebas](../../tests/README.md#resultados-registrados). Las mediciones anteriores solo describen la versión en que se obtuvieron.

## 5. Límites conocidos y fuera del alcance

El planificador genera una vista previa semanal a partir de las asignaturas, actividades pendientes, clases, días libres, franja diaria, duración y descanso indicados. Los bloqueos puntuales y los parámetros del plan se guardan en `localStorage` por cuenta/navegador; el servidor no persiste sesiones generadas. Por eso todavía no se pueden completar sesiones ni replanificar automáticamente las no realizadas.

Los objetivos semanales de asignaturas y actividades compiten por las franjas con las tareas/entregas en modo automático (objetivo semanal 0). La distribución tiene en cuenta el tiempo ya asignado y la urgencia del plazo; las asignaturas se ponderan por prioridad y dificultad. Si quedan huecos, se siguen repartiendo entre las actividades pendientes y las asignaturas. Los exámenes utilizan el tiempo de su asignatura asociada.

La importación de horarios desde imágenes y las estadísticas basadas en un historial real de estudio siguen pendientes. Los To-Dos rápidos (HU27) son independientes de las tareas, entregas y exámenes planificables (HU04).

## 6. Verificación de las funcionalidades

Para comprobar cada funcionalidad, el equipo contrasta el comportamiento de la aplicación con los criterios de aceptación de la historia correspondiente. La [tabla de trazabilidad](../entrega-final/04-Codigo-y-pruebas.md#trazabilidad-entre-historias-y-pruebas) relaciona las historias entregadas con las pruebas y sus resultados.

El 23 de noviembre de 2026, tras corregir los flujos de reparto y tareas/entregas, `npm.cmd run test:all` pasó con 157 pruebas Jest y 178 pruebas Python. La integración externa de ajedrez y escudos no se prueba en vivo; la documentación de pruebas recoge otras limitaciones.
