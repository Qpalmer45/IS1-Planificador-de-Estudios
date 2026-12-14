# Cierre del Sprint Final

**Grupo 6 · Ingeniería del Software I · Balance al 14 de diciembre de 2026.** El **15 de diciembre** era el objetivo interno del sprint. La **entrega oficial es el 18 de diciembre**, mediante una release en GitHub. Este balance recoge lo documentado hasta esta fecha; no acredita que la release ya esté publicada.

### Qué planeamos

Resolver los hallazgos de las RTF, cerrar el alcance del producto, reunir las pruebas y preparar la memoria. El [plan inicial](../Guia_Sprint_Final_IS1.pdf) contemplaba publicar la aplicación en un servidor. El equipo decidió aplazar ese despliegue y dejar el [arranque local](Memoria%20Final.md#cómo-ejecutar-studyplan-en-local) listo para la evaluación. La entrega en GitHub se mantiene.

### Qué entregamos en el incremento

| Resultado | Ejemplo y evidencia |
| --- | --- |
| **HU27 — To-Dos** | Se añadió la búsqueda parcial por título sin distinguir mayúsculas, combinable con el filtro de estado. Jest comprueba la combinación, el estado vacío y qué ocurre al limpiar la búsqueda. [Issue #37](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/37) · [Pruebas](../../tests/app.test.js) |
| **HU41 — Métricas de Inicio** | Se corrigió el caso de 768 px: dos columnas en lugar de tres. Se añadió una prueba de distribución y se documentó la comprobación en Chromium. [Issue #51](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/51) · [Prueba de diseño](../../tests/test_dashboard_layout.py) |

Ambos cambios se integraron en [`dbb464c`](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/dbb464c9c267b4e22e73d20352a8ed7e6fcfd97f). La ejecución registrada dio **219/219 en Python y 171/171 en Jest**. El [registro por versión](../../tests/README.md#resultados-registrados) distingue esa ejecución de la comprobación de la etiqueta final. Los informes de las RTF y sus correcciones se reúnen en el [índice y seguimiento](../rtf/README.md).

### Qué quedó fuera

El backlog recoge **21 historias terminadas, 9 absorbidas y 18 abiertas**. Entre las [18 fuera de la entrega](HU-fuera-de-la-entrega.md) están la disponibilidad recurrente por día, las horas realmente estudiadas y las mejoras específicas de accesibilidad. No se ofrece un servidor público como parte de esta entrega.

### Qué aprendimos: review y retrospectiva

En el [balance de la review](Sprint%20reviews.md#sprint-final) constan los cierres de HU27 y HU41, el arranque en local y las comprobaciones todavía pendientes de la release y de las RTF. No consta un acta de aceptación formal del Product Owner. En el [balance retrospectivo](Sprint%20retrospectives.md#sprint-final) recogimos una lección: cerrar una issue no basta si queda sin cumplir un criterio. Para futuros sprints proponemos que otra persona repita ese caso y anote el resultado y el commit en la issue antes de moverla a `Done`.
