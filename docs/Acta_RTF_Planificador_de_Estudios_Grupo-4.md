# Acta de la reunión de Revisión Técnica Formal

Planificador de Estudios · Ingeniería del Software I

| Campo | Detalle |
| --- | --- |
| Reunión | 30 de noviembre de 2026 |
| Producto revisado | Planificador de Estudios del Grupo 6. Repositorio Qpalmer45/IS1-Planificador-de-Estudios, rama main, y su wiki. |
| Informe de partida | RTF del Grupo 4, fechada el 29 de noviembre de 2026. Versión examinada: commit 6169443. |

## 1. Asistentes y roles

| Asistente | Grupo | Papel en la reunión |
| --- | --- | --- |
| Joaquín Palmer Pifarré | Grupo 6 | Representante del equipo revisado |
| Yong Sheng Zhou Zhou | Grupo 6 | Representante del equipo revisado |
| David Peñaranda Ortega | Grupo 4 | Jefe de revisión y registrador |
| Jaime Martin Berges | Grupo 4 | Revisor |

## 2. Orden del día

1. Presentación del Planificador y del alcance de la revisión.
2. Exposición de los hallazgos del Grupo 4 y respuesta del equipo revisado.
3. Registro de las modificaciones, las justificaciones y los puntos pendientes.
4. Dictamen y seguimiento de las correcciones.

## 3. Desarrollo de la reunión

La reunión toma como referencia la inspección del backlog, las historias de usuario, las actas de los sprints 1–5, la gestión de riesgos, el código y las pruebas. El Grupo 4 identificó 19 hallazgos: 3 graves, 7 moderados y 9 leves. Los tres graves afectan al proceso de desarrollo y a su documentación.

En la versión inspeccionada pasaron las 203 pruebas de Python y las 166 de Jest, incluidas 5 de minijuegos ejecutadas por separado. El Grupo 4 midió un 91 % de cobertura del backend. De sus 44 pruebas exploratorias pasaron 41. Son resultados de la inspección del 29 de noviembre.

## 4. Hallazgos y respuesta del equipo revisado

### 4.1 Defectos graves

#### G-01 · Revisión de cambios y líneas base

Observación del Grupo 4. El informe señaló que la revisión por otro integrante prevista en la definición de terminado era difícil de acreditar y que faltaban referencias para reproducir cada entrega.

Posición de Joaquín: justificado. Se presentó la definición de terminado y existe un ejemplo de revisión en la PR #30. Además, el repositorio publica las etiquetas sprint-1, sprint-2, sprint-3 y sprint-4.

Seguimiento. Las cuatro etiquetas identifican entregas concretas. La guía del repositorio deja para el cierre del Sprint 5 la confirmación de su versión y pide registrar una revisión por otro integrante. La justificación del equipo se consigna con ese alcance.

#### G-02 · Estados contradictorios en el backlog

Observación del Grupo 4. Una misma historia puede aparecer con estados diferentes en la issue, la ficha y la wiki. En HU02, por ejemplo, la issue figura cerrada y la ficha la describe como «Preparada».

Posición de Joaquín: se modificará. Se reconoce que esa discrepancia impide saber si la historia cumple sus criterios. Se revisarán primero HU02, HU16, HU11 y HU45–HU47.

Seguimiento. La propuesta es registrar el estado en la issue, conservar los criterios en la ficha y enlazarlos desde la wiki. La comprobación consistirá en seguir una historia desde el índice hasta su decisión de aceptación y su evidencia.

#### G-03 · Extras del producto y funciones centrales pendientes

Observación del Grupo 4. Los minijuegos y la personalización se incorporaron mientras seguían pendientes funciones de edición, finalización y replanificación de sesiones.

Posición de Joaquín: parcialmente justificado. Los extras tienen historias propias. Queda por justificar su prioridad frente a HU10, HU14 y HU15 y qué parte del trabajo pertenecía a la selección inicial del sprint.

Seguimiento. Recoger en el acta del Sprint 5 la diferencia entre lo previsto y lo entregado. Queda pendiente que el Product Owner deje registrada la prioridad de las funciones centrales.

### 4.2 Defectos moderados

| ID | Observación del Grupo 4 | Posición y seguimiento |
| --- | --- | --- |
| M-01 | Actas incompletas y duración irregular de los sprints. | Parcialmente justificado. Entre las mejoras recogidas figuran la retrospectiva del Sprint 3 y la ampliación del acta del Sprint 5. Queda por explicar la duración del Sprint 2 y documentar el avance con datos de cada sprint. |
| M-02 | Estimaciones expresadas en días en lugar de puntos de historia. | Justificado. El equipo eligió días porque podía interpretar la unidad al planificar. Se conserva esa decisión. La documentación puede precisar cómo se llegó a cada estimación. |
| M-03 | El análisis INVEST marca HU06 como independiente pese a sus siete relaciones. | Se mejorará. Revisar cuáles son dependencias que bloquean la entrega y cuáles son datos o reglas opcionales. Ajustar la ficha y los criterios de aceptación al alcance real. |
| M-04 | Incoherencias en la clasificación y el seguimiento de riesgos. | Se mejorará. Corregir R10 conforme a la matriz, unificar el recuento de riesgos prioritarios, completar el plan de R9 y revisar la clasificación de la medida de R4. |
| M-05 | Concentración de lógica en app.py, convenciones inconsistentes y una consulta obsoleta en recordatorios. | Sin actuación acordada. El equipo deja constancia de la observación. La reunión no incorpora una refactorización ni da por corregida la consulta. |
| M-06 | Falta un plan explícito de pruebas; importar la aplicación puede inicializar la base de desarrollo. | Se mejorará. Configurar la base temporal antes de cargar la aplicación, comprobar que la base de desarrollo queda intacta y documentar cómo reproducir la medición de cobertura. |
| M-07 | Requisitos no funcionales, como la facilidad de uso, sin criterios medibles. | Sin actuación acordada. La observación queda registrada para una revisión posterior. |

### 4.3 Defectos leves

El equipo revisado atenderá estos detalles si dispone de tiempo. En L-08, la RTF ya distingue la corrección del comportamiento de la gestión pendiente en GitHub.

| ID | Observación | Posible ajuste |
| --- | --- | --- |
| L-01 | El comando habitual de Jest omite los minijuegos. | Incluir la suite en el comando habitual y comprobar que se ejecutan sus cinco casos. |
| L-02 | La documentación alterna nombres del producto y conserva expresiones dirigidas al equipo. | Unificar «Planificador de Estudios» y revisar la redacción de las fichas. |
| L-03 | Las cifras de pruebas y otros recuentos difieren entre documentos. | Referenciar una tabla de resultados que identifique la fecha y el commit. |
| L-04 | La clave de sesión figura en el código y la depuración está activada. | Configurar la clave mediante el entorno y desactivar la depuración por defecto. |
| L-05 | La portada de la wiki dificulta localizar la documentación. | Enlazar desde la portada las actas, el backlog, los riesgos y las pruebas. |
| L-06 | Se admiten asignaturas duplicadas y nombres excesivamente largos. | Definir longitud máxima y unicidad por usuario; probar ambos límites. |
| L-07 | El registro y el acceso recortan los espacios de la contraseña. | Respetar la cadena introducida y comprobar el acceso con la contraseña exacta. |
| L-08 | Las incidencias #34 y #35 siguen abiertas. | Comportamiento ya corregido según la RTF. La API devolvió 404 para la tarea inexistente y 400 para el valor inválido de completada. Pendiente: enlazar la evidencia y cerrar ambas incidencias. |
| L-09 | El historial concentra numerosos commits en una cuenta y en pocos días. | Identificar responsables y revisores en las historias para acreditar el reparto efectivo del trabajo. |

## 5. Acciones de seguimiento

| Hallazgos | Acción pendiente | Evidencia para la comprobación |
| --- | --- | --- |
| G-02 | Conciliar los estados del backlog. | Issue, ficha y decisión de aceptación coherentes. |
| G-03 | Documentar la selección del sprint y la prioridad de las funciones centrales. | Acta del Sprint 5 y decisión del Product Owner. |
| M-01, M-03 y M-04 | Completar el seguimiento de los sprints y revisar HU06 y la matriz de riesgos. | Actas, ficha INVEST y registro de riesgos actualizados. |
| M-06 | Aislar la base de pruebas y documentar su ejecución. | Prueba con base temporal y comando reproducible. |

## 6. Informe sumario

De los tres graves, el equipo revisado justifica G-01, se compromete a modificar G-02 y justifica parcialmente G-03. Entre los moderados, M-01 queda parcialmente justificado, M-02 queda justificado y se prevén mejoras en M-03, M-04 y M-06. M-05 y M-07 quedan registrados sin acción acordada. Los nueve leves quedan sujetos al tiempo disponible.

## 7. Dictamen

Aceptar con modificaciones, sin necesidad de una nueva RTF. Es el dictamen propuesto por el Grupo 4.

El seguimiento se realizará mediante las evidencias de las correcciones en el repositorio y la wiki. La conformidad de los participantes queda pendiente de firma.

## 8. Registro de conformidad

| Participante | Representación | Firma |
| --- | --- | --- |
| Joaquín Palmer Pifarré | Equipo revisado | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Yong Sheng Zhou Zhou | Equipo revisado | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| David Peñaranda Ortega | Grupo 4 · Revisión | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Jaime Martin Berges | Grupo 4 · Revisión | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |

**Documentación de referencia:** [RTF recibida](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/main/docs/Informe-RTF-Planificador-de-Estudios.pdf) · [Guía de seguimiento](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/main/docs/Guia-resolucion-RTF.md) · [Etiquetas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/tags) · [Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki)
