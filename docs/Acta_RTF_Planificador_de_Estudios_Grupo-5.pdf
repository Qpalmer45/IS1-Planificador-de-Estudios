# Acta de la reunión de Revisión Técnica Formal · Planificador de Estudios

| Campo | Detalle |
|---|---|
| Proyecto revisado | Planificador de Estudios |
| Producto | Aplicación web de planificación académica, API Flask, base de datos SQLite, pruebas, historias de usuario y wiki de los sprints |
| Informe de partida | RTF del 22/11/2026 sobre el código en `4e14f3a` y la wiki del 17/11. Recoge 31 observaciones: 1 crítica, 14 importantes y 16 leves. |
| Versión contrastada | Rama `main`, commit `1654226`, y wiki consultada el 30/11/2026 |
| Fecha efectiva de la reunión | Pendiente de confirmar |
| Estado del acta | Borrador para la reunión. Las verificaciones técnicas están realizadas. Queda completar los acuerdos de seguimiento y sus responsables. |

## 1. Asistentes y roles

| Asistente | Grupo | Papel en la reunión |
|---|---|---|
| Antonio Bucciarelli Imbrondone | Grupo 6 | Representante del grupo revisado |
| Iñigo Cueto Hernández | Grupo 5 | Revisor |
| Diego Bañares Díez | Grupo 5 | Revisor |

## 2. Agenda propuesta

1. Presentar el producto y las dos versiones examinadas.
2. Revisar las 31 observaciones y acordar la postura del equipo ante cada una.
3. Confirmar las correcciones comprobadas y asignar responsables y fechas a las acciones pendientes.
4. Decidir si se acepta la versión revisada y registrar el acuerdo.


## 3. Antecedentes para la reunión

### 3.1 Exposición del producto por el equipo revisado

El Planificador permite gestionar asignaturas, tareas, entregas, exámenes y horarios de clase. A partir de estos datos genera una vista semanal de estudio y muestra recordatorios de las próximas fechas académicas. El informe inicial comprobó los recorridos principales por la API y el aislamiento de los datos entre cuentas. También detectó que un error de JavaScript impedía utilizar la sección de actividades desde el navegador, aunque la API respondía correctamente.

Para preparar la reunión se repitieron las pruebas en la versión original y en la actual, se recorrió la interfaz en Chromium y se contrastaron los resultados con las fichas de las historias y con las versiones de la wiki. La numeración y la gravedad que siguen son las del informe recibido.

## 4. Observaciones y respuesta propuesta del equipo revisado

Cada fila conserva el número y la gravedad del informe del 22/11. La posición indica cómo se propone responder a esa observación. La última columna indica qué se puede dar por resuelto y qué trabajo queda a fecha del 30/11.

| Posición propuesta | Qué significa en esta acta |
|---|---|
| Aceptada | La revisión respalda la observación tal como se formuló. Puede haberse corregido desde entonces. |
| Aceptada con matiz | Se reconoce el hecho señalado. La evidencia precisa su alcance, las condiciones en que ocurre o la conclusión que puede extraerse. |
| Justificada | El requisito vigente o el comportamiento documentado explica por qué se propone mantener la solución actual respecto a lo señalado. |


### 4.1 Observación crítica

| Nº | Observación original | Posición propuesta | Motivo según la revisión | Estado y siguiente paso |
|---|---|---|---|---|
| 1 | La sección «Tareas, entregas y exámenes» no funciona. | **Aceptada** | Se reprodujo el error de sintaxis en la línea 34 de la versión revisada. Tras la corrección en `c3de7ba`, se crearon, editaron y eliminaron una tarea, una entrega y un examen en Chromium sin errores JavaScript durante el recorrido. | Validar el cierre del punto con la comprobación en Chromium. |

### 4.2 Observaciones importantes

| Nº | Observación original | Posición propuesta | Motivo según la revisión | Estado y siguiente paso |
|---|---|---|---|---|
| 2 | Fallan pruebas del backend. | **Aceptada** | Se reprodujeron los seis fallos y un error entre las 163 pruebas antiguas. En la versión actual pasan las 203. El comportamiento del planificador se valora por separado en el punto 8. | Validar el cierre de los fallos de la batería original. El resultado semanal se decide en el punto 8. |
| 3 | La prueba de tareas comprueba texto sin ejecutar el módulo. | **Aceptada** | La prueba actual comprueba la sintaxis y ejecuta el módulo sobre un formulario simulado. Verifica la creación de una actividad y el cambio de su asignatura. | Validar el cierre con la prueba que ejecuta el módulo. |
| 4 | Borrar una asignatura deja referencias huérfanas. | **Aceptada** | Tras borrar la asignatura mediante la API, la tarea y el examen conservaban su identificador. SQLite carece de clave foránea para esa relación. La tarea admite quedar sin asignatura y el examen exige una. El criterio de borrado debe contemplar ambos casos. | Pendiente de corrección. Acordar qué ocurre con cada tipo de actividad y comprobar también los datos existentes. |
| 5 | HU12 exige prioridad para las tareas académicas. | **Aceptada con matiz** | La ficha revisada mencionaba la prioridad de las tareas. Hoy HU12 exige guardar dificultad y prioridad por asignatura. Las actividades con plazo se ordenan por fecha y los To-Dos rápidos tienen prioridad visual. La aplicación recoge esta distinción. Queda alinear el README con la ficha vigente. | Actualizar el README para distinguir prioridad de asignatura, fecha de actividad y prioridad de To-Do. |
| 6 | HU03 exige indicar la importancia de un examen. | **Justificada** | La ficha original pedía importancia manual. HU03 quedó absorbida en HU04 y el examen toma el objetivo semanal de su asignatura. La prioridad y la dificultad ponderan la materia, y el examen influye en la preparación. Con dos materias con examen se observó que la de mayor peso podía aparecer antes aunque su examen fuese posterior. | Ratificar que HU04 sustituye a HU03 y dar por explicado el cálculo vigente. |
| 7 | La clave de sesión está en el código público. | **Aceptada** | La aplicación sigue configurando una clave fija. Una instancia que utilice ese valor expone la integridad de sus sesiones. Se comprobó el código y queda sin verificar la configuración de cualquier despliegue. | Pendiente de corrección. Usar una clave propia por entorno y rotarla donde se haya utilizado la publicada. |
| 8 | El plan supera ampliamente un objetivo de 95 minutos. | **Aceptada con matiz** | Con una materia, siete días disponibles de 16:00 a 21:00, bloques de 60 min y descansos de 15 min, la versión original asignó 28 h en 29 sesiones y la actual 27 h 35 min en 28. El motor reserva el objetivo y distribuye después el sobrante. HU06 contempla ese reparto. Conviene acordar qué debe recibir una materia con objetivo explícito cuando es la única disponible. | Acordar si 95 minutos son un mínimo o un límite y repetir el caso con el total esperado por escrito. |
| 9 | El servidor arranca en depuración. | **Aceptada con matiz** | Ejecutar `python app.py` activa `debug=True`. Por defecto escucha en la interfaz local. La exposición efectiva depende del despliegue. | Desactivar la depuración por defecto y verificar el arranque en el entorno utilizado. |
| 10 | Faltan rutas en la documentación de la API. | **Aceptada** | El manual ya recoge actividades, temas, recordatorios, plan y escudos, incluida la vista previa semanal. Quedan por incorporar rutas posteriores de preferencias de estudio y minijuegos. | Validar el cierre para las rutas citadas. Añadir las rutas posteriores de preferencias y minijuegos. |
| 11 | La retrospectiva del sprint 3 está vacía. | **Aceptada** | En la versión examinada estaban los encabezados vacíos. La actualización del 29/11 recoge resultados, dificultades y aprendizajes. | Validar el cierre con la retrospectiva del 29/11. |
| 12 | El sprint 5 carece de planificación y backlog. | **Aceptada** | La página del 17/11 solo contenía los datos básicos. La actual incluye objetivo, planificación y selección de historias. El historial acredita cuándo se documentaron. | Validar el cierre documental indicando cuándo se completó la planificación. |
| 13 | La review del sprint 4 atribuye al cierre avances posteriores. | **Aceptada con matiz** | Se confirmaron 119 commits posteriores al cierre entre los 173 revisados. La etiqueta retrospectiva `sprint-4` apunta a `bf8af39`, que ya incluía dificultad y prioridad de asignaturas en la interfaz y el servidor. La descripción antigua extendía la prioridad a las tareas sin distinguir actividades académicas y To-Dos. | Precisar en la review qué incluía la versión de cierre y qué se incorporó después. |
| 14 | Falta evidencia del cumplimiento de la definición de terminado. | **Aceptada con matiz** | Las pruebas actuales pasan, hay tres ramas remotas visibles y existen etiquetas de cierre para los sprints 1–4. La PR nº 30 aporta un ejemplo. Para otros cambios sigue pendiente acreditar la revisión por otra persona antes de la integración. | Vincular cada cambio pendiente de acreditar con la evidencia de su revisión. |
| 15 | Una cuenta concentra el 88 % de los commits. | **Aceptada con matiz** | El autor principal figura en 153 de 173 commits en la versión revisada y en 232 de 306 en la actual. Para valorar el reparto de trabajo conviene incorporar las aportaciones de análisis, pruebas, documentación y revisión. | Registrar las aportaciones de análisis, pruebas, documentación y revisión antes de valorar el reparto. |

### 4.3 Observaciones leves

| Nº | Observación original | Posición propuesta | Motivo según la revisión | Estado y siguiente paso |
|---|---|---|---|---|
| 16 | Se admiten asignaturas duplicadas. | **Aceptada con matiz** | Dos altas de «Álgebra» en una cuenta devolvieron 201 e identificadores distintos. Queda acordar si el nombre debe ser único por cuenta. | Acordar si se permiten nombres repetidos por cuenta y probar la regla elegida. |
| 17 | El plan aparece como «Próximamente». | **Aceptada con matiz** | La pestaña ya abre el plan. La tarjeta de Inicio conserva el rótulo antiguo y puede inducir a pensar que la función está pendiente. | Actualizar el texto de la tarjeta de Inicio y comprobar que coincide con la pestaña. |
| 18 | HU19 carece de recordatorios de sesiones. | **Justificada** | La ficha original incluía sesiones. La vigente limita los avisos a tareas, entregas y exámenes. Como seguimiento distinto, CA02 pide identificar la asignatura asociada y la respuesta de la API la omitió en la tarea y el examen probados. | Ratificar el alcance actual de HU19. Revisar por separado la asignatura que CA02 pide mostrar. |
| 19 | El script de frontend omite las pruebas de avatares. | **Aceptada** | El script ya incluye `avatar-flags.test.js`. Pasaron 161 pruebas en 9 suites. Con descubrimiento automático pasaron 166 en 10 suites. La diferencia corresponde a cinco pruebas de minijuegos. | Validar la inclusión de avatares y añadir las cinco pruebas de minijuegos a la ejecución habitual. |
| 20 | El README de pruebas usa un comando que omite el planificador. | **Aceptada** | Las dos guías de Python utilizan ya el patrón completo `test_*.py`. La ejecución limitada figura como opción. Queda actualizar los recuentos documentados de Jest. | Validar la corrección del comando de Python y actualizar las cifras de Jest. |
| 21 | Cuesta relacionar cada prueba con su historia y criterio. | **Aceptada con matiz** | Las fichas enlazan archivos de pruebas y varios casos identifican la historia. La correspondencia con cada criterio de aceptación sigue siendo parcial. | Completar los enlaces entre cada criterio de aceptación y la prueba correspondiente. |
| 22 | Faltan tres tablas en la documentación de SQLite. | **Aceptada** | El manual pasó de cinco a ocho tablas documentadas. Una base nueva contiene nueve. Falta incorporar `preferencias_estudio`. | Añadir la novena tabla al manual y contrastarlo con una base nueva. |
| 23 | Ninguna issue aparece cerrada. | **Aceptada** | En el contraste del 30/11 figuraban 27 issues cerradas, entre ellas HU03 y HU12. | Validar el cierre con el registro de las 27 issues cerradas. |
| 24 | El README omite HU03 y HU06. | **Aceptada** | El resumen principal sigue sin mencionar esos identificadores. La ficha de HU03 explica su absorción. Conviene reflejar en el README esa relación y la generación semanal de HU06. | Añadir al README la relación HU03–HU04 y el objetivo de HU06. |
| 25 | El backend está concentrado en un archivo extenso. | **Aceptada con matiz** | `app.py` tiene 2.255 líneas y concentra rutas, inicialización e integraciones. El motor semanal ya reside en `planificador.py`. Se considera una cuestión de mantenimiento. | Valorar qué responsabilidades de app.py conviene trasladar a módulos propios. |
| 26 | Se recortan espacios de las contraseñas. | **Aceptada** | Se registró una cuenta con espacios exteriores y se pudo entrar con la variante recortada. Registro y acceso aplican la misma transformación. | Acordar el tratamiento de los espacios y comprobar registro y acceso con la regla elegida. |
| 27 | Los escudos de ESPN carecen de historia asociada. | **Aceptada** | La función cuenta con documentación y pruebas. En el backlog revisado falta una HU específica que explique su encaje y prioridad. | Vincular la función con una historia que recoja su finalidad y prioridad. |
| 28 | Las migraciones se aplican manualmente al arrancar. | **Aceptada con matiz** | Importar el módulo inicializa o migra la base predeterminada. El README de pruebas ya advierte de este comportamiento. Queda verificar los cambios de esquema sobre bases de versiones anteriores. | Probar la migración con una base de una versión anterior y comprobar la conservación de datos. |
| 29 | Falta seguimiento de riesgos por sprint. | **Aceptada con matiz** | La retrospectiva del sprint 3 recoge el efecto de los exámenes y del esfuerzo de pruebas. El registro por sprint de cambios, decisiones y responsables sigue siendo parcial. | Completar por sprint los cambios de riesgo, las decisiones y sus responsables. |
| 30 | El documento de riesgos utiliza cifras contradictorias. | **Aceptada** | La lista identifica cinco riesgos, el plan menciona cuatro y «Top 3», y desarrolla cuatro. Queda unificar el texto con la selección efectiva. | Unificar las cifras de la lista, el plan y la selección de riesgos. |
| 31 | La portada de la wiki y el título del sprint 2 requieren revisión. | **Aceptada con matiz** | La portada ya enlaza el backlog, aunque mantiene el saludo inicial y pocos accesos. El título del sprint 2 conserva los dos puntos finales. | Revisar los accesos de la portada y corregir la puntuación del título del sprint 2. |

### 4.4 Aclaraciones sobre las historias de usuario

Los puntos 5, 6 y 18 se explican por cambios documentados de alcance en HU12, HU03 y HU19. Para el punto 8, un ejemplo de aceptación compartido entre HU13 y HU06 permitiría fijar cuánto tiempo adicional puede recibir una asignatura tras cubrir su objetivo y qué debe mostrar la interfaz al estudiante.

## 5. Acciones propuestas para acuerdo y seguimiento

| Puntos | Acción propuesta | Evidencia para verificar el cierre |
|---|---|---|
| 4 | Acordar el tratamiento de tareas y exámenes al eliminar su asignatura y aplicarlo también a datos existentes. | Alta de ambos tipos, borrado y consulta posterior. Toda actividad conserva una relación válida según la regla acordada. |
| 7 y 9 | Configurar una clave propia por entorno y desactivar la depuración por defecto. Rotar la clave si se utilizó en una instancia desplegada. | Comprobación de la configuración de arranque y de las sesiones en el entorno correspondiente. |
| 8 | Acordar si el objetivo semanal es una reserva mínima o un límite, y cómo se asignan los sobrantes. | Repetir el caso de 95 min con toda la semana disponible y comparar el total con el resultado acordado. |
| 5, 6, 16 y 18 | Ratificar los requisitos vigentes y resolver la regla sobre nombres duplicados. | README coherente con HU12, relación HU03–HU04 documentada, prueba de duplicados y comprobación de la asignatura en los recordatorios. |
| 10, 17, 19–22 y 24 | Completar las guías, la cobertura de pruebas y los textos de la interfaz según las acciones de cada fila. | Rutas y tablas documentadas, suites incluidas en el script y enlaces entre criterios y pruebas. |
| 13–15, 27 y 29–31 | Completar la documentación de entregas, revisiones, aportaciones, backlog y riesgos. | Desde la wiki se localizan la versión entregada, su revisión y las decisiones adoptadas. |
| 25 y 28 | Valorar la organización del backend y verificar las migraciones. | Comparación de una base nueva y una antigua tras la migración, con sus datos conservados. |
| 26 | Acordar cómo tratar los espacios exteriores en las contraseñas. | Comprobación del criterio acordado tanto en el registro como en el acceso. |

Responsables y fechas de seguimiento pendientes de acuerdo en la reunión.

## 6. Informe sumario

| Postura propuesta | Cantidad | Observaciones |
|---|---:|---|
| Aceptada | 16 | 1, 2, 3, 4, 7, 10, 11, 12, 19, 20, 22, 23, 24, 26, 27, 30 |
| Aceptada con matiz | 13 | 5, 8, 9, 13, 14, 15, 16, 17, 21, 25, 28, 29, 31 |
| Justificada | 2 | 6, 18 |

El recuento comprende las 31 observaciones. Las posturas se someten a ratificación en la reunión.

El informe inicial propuso rechazar la versión del 22/11 y repetir una revisión breve tras corregir los problemas críticos e importantes. El contraste del 30/11 confirma la corrección del bloqueo de la interfaz y la recuperación de la batería de backend. También documenta los cambios de alcance que explican varias diferencias entre las fichas antiguas y el producto actual.

Para valorar la aceptación quedan especialmente relevantes la integridad de las actividades al borrar asignaturas, la configuración de sesiones y depuración, y el resultado esperado del plan semanal. Las pruebas automatizadas pasan en la versión contrastada y el caso de los 95 minutos sigue siendo reproducible con disponibilidad amplia.

**Referencias de contraste**

- [Versión de la RTF original](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/tree/4e14f3a) · [Versión verificada el 30/11](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/tree/1654226) · [Corrección del flujo de actividades](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c3de7ba)
- [Historias de usuario vigentes](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/1654226/docs/Historias-de-usuario.md) · [Motor semanal](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/1654226/planificador.py) · [Pruebas de objetivos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/1654226/tests/test_objetivos_semanales.py)
- [Wiki de sprints y riesgos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki) · [Versión de cierre del sprint 4](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/tree/sprint-4)

## 7. Decisión final

- [ ] Se acepta.
- [x] Se acepta con cambios y verificación posterior.
- [ ] Se requiere una nueva revisión antes de la aceptación.

## 8. Registro de revisión y firmas

| Nombre | Rol | Firma |
|---|---|---|
| Antonio Bucciarelli Imbrondone | Representante del grupo revisado | |
| Iñigo Cueto Hernández | Revisor | |
| Diego Bañares Díez | Revisor | |
