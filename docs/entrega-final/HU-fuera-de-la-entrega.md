# Historias de usuario fuera de la entrega final

Este anexo desarrolla las 18 historias abiertas del [apartado 2.6 de la Memoria Final](Memoria%20Final.md#26-product-backlog). Las nueve absorbidas se contabilizan aparte; una historia absorbida no se considera automáticamente descartada.


Al 14/12/2026 quedan 18 historias abiertas en el [índice del backlog](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/main/docs/scrum/Indice-backlog.md). El [catálogo](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/main/docs/entrega-final/Historias-de-usuario.md) conserva sus criterios de aceptación. Las nueve historias absorbidas se contabilizan aparte.

| Historia de usuario | Trabajo pendiente | Referencia |
|---|---|---|
| **HU02 · Disponibilidad semanal** | Guardar franjas de estudio recurrentes distintas por día de la semana. La franja general y los bloqueos puntuales de HU06 no cubren esa necesidad. | [#2](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/2) |
| **HU10 · Edición manual de sesiones** | Guardar sesiones individuales en SQLite para cambiar su fecha o duración, detectar conflictos y conservar los ajustes al regenerar el plan. | [#10](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/10) |
| **HU14 · Sesiones completadas y estado de seguimiento** | Guardar el estado de cada sesión por cuenta y mostrarlo en el calendario. Hoy se conserva el último plan en el navegador. | [#14](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/14) |
| **HU15 · Replanificación de sesiones pendientes** | Detectar sesiones vencidas o no realizadas y buscar nuevos huecos. Depende de la persistencia de sesiones y del seguimiento de HU14. | [#15](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/15) |
| **HU17 · Importación del horario mediante imagen** | Extraer clases de una imagen y permitir corregir la propuesta antes de guardarla en HU05. Se mantiene la entrada manual. | [#17](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/17) |
| **HU18 · Estadísticas y seguimiento del estudio** | Resumen semanal de horas estudiadas calculadas a partir de sesiones completadas, desglose por asignatura y seguimiento de sesiones realizadas y no realizadas. Las horas planificadas que muestra la aplicación no equivalen a horas estudiadas. | [#18](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/18) |
| **HU30 · Navegación completa mediante teclado** | Recorrido de las vistas principales sin ratón, con un orden lógico y foco visible en todos los controles. | [#38](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/38) |
| **HU31 · Etiquetas accesibles para lectores de pantalla** | Nombres accesibles de controles, estructura semántica y anuncios de estado en las vistas principales. | [#39](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/39) |
| **HU32 · Modo de alto contraste** | Modo específico de alto contraste, con selector y preferencia guardada. No equivale al modo oscuro. | [#40](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/40) |
| **HU33 · Adaptación a texto ampliado** | Compatibilidad verificada con zoom al 200 % sin perder información ni acceso a las acciones principales. | [#41](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/41) |
| **HU34 · Preferencia de movimiento reducido** | Adaptación de animaciones y transiciones a la preferencia del sistema de reducir movimiento. | [#42](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/42) |
| **HU35 · Errores de formularios comprensibles y accesibles** | Mensajes claros junto a cada campo inválido y asociados a él para que los lectores de pantalla puedan anunciarlos. | [#43](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/43) |
| **HU36 · Exportación del calendario a archivo ICS** | Generar un archivo ICS descargable a partir del plan semanal de HU06 y HU07. | [#44](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/44) |
| **HU37 · Exportación de datos personales** | Reunir asignaturas, clases, actividades, notas rápidas y sesiones disponibles de la cuenta en un archivo JSON versionado. | [#45](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/45) |
| **HU38 · Deshacer eliminación de una tarea rápida** | Permitir recuperar una nota rápida durante un intervalo breve tras borrarla en HU27. | [#46](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/46) |
| **HU39 · Confirmación antes de descartar cambios** | Detectar cambios sin guardar al salir de los formularios de asignaturas, actividades y clases y pedir confirmación. | [#47](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/47) |
| **HU43 · Recuperación segura de contraseña** | Enviar un enlace de recuperación por correo, validar su caducidad y uso único e invalidar las sesiones anteriores al cambiar la contraseña. | [#53](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/53) |
| **HU48 · Ranking privado de horas reales de estudio con amigos** | Separar amistades, cronómetro de tiempo real y clasificación privada. El tiempo programado en HU06 no acredita horas estudiadas. | [#55](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/55) |

## Motivos documentados

Para HU10, HU14 y HU15 se priorizó la estabilidad del plan semanal y la comprobación de las correcciones de las RTF. Las tres requieren guardar sesiones individuales.

**HU18 y HU30 a HU35.** Estas historias quedan fuera **por falta de tiempo y por fallos en la organización del trabajo**. Con el margen disponible, se priorizaron las funciones esenciales para entregar una versión operativa del planificador. Esto no significa que la accesibilidad carezca de importancia: las mejoras concretas de esta lista no entran en el alcance de esta entrega y quedan como trabajo pendiente para una versión posterior.
