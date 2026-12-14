# Documentación técnica y de usuario

Introducción técnica alineada con el alcance, el arranque y el estado de la [Memoria Final](../entrega-final/Memoria%20Final.md).

En esta carpeta dejamos los documentos que explican cómo está planteado el proyecto, qué partes funcionan actualmente y cómo ponerlo en marcha.

1. [Alcance y funcionalidades](01-Alcance-y-funcionalidades.md): objetivo del producto, estado de las funcionalidades y criterios de calidad.
2. [Arquitectura y diseño](02-Arquitectura-y-diseno.md): tecnologías, archivos y recorrido de una petición.
3. [Base de datos](03-Base-de-datos.md): tablas SQLite y relaciones actuales.
4. [API](04-API.md): rutas Flask, JSON, respuestas y errores.
5. [Manual de instalación y uso](05-Manual-instalacion-y-uso.md): pasos para ejecutar la web y probarla.

La documentación distingue entre **funcionalidades implementadas**, **implementaciones parciales** y **trabajo pendiente**. La existencia de una pantalla o de una issue cerrada no sustituye la verificación de sus criterios de aceptación.

HU05 permite registrar clases y días o períodos no lectivos. El plan usa una franja general y bloqueos puntuales (HU06); la disponibilidad recurrente por día de HU02 sigue fuera del alcance. La vista del plan se conserva en el navegador, pero las sesiones no se persisten en SQLite.

Otros documentos útiles:
- [Historias de usuario](../entrega-final/Historias-de-usuario.md)
- [Análisis INVEST](../scrum/Analisis-INVEST-Historias-de-Usuario.md)
- [Pruebas](../../tests/README.md)
- [README principal](../../README.md)
