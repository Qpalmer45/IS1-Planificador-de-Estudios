# Seguimiento de las RTF recibidas

Una fila por hallazgo: 19 del Grupo 4 y 31 del Grupo 5. Se conserva la numeración de cada informe. Cuando un mismo cambio resuelve dos entradas, ambas se enlazan entre sí. Los originales y las actas están en el [índice de RTF](README.md).

**Estados:** pendiente de decisión · por corregir · corregido pendiente de verificar · verificado · justificado con evidencia · aplazado con motivo. «Aceptada» en el acta no significa corregida: la tarea sigue abierta hasta que haya evidencia.

**Última revisión del registro:** 08/12/2026 sobre `main` en `de23032`. Ese día pasaron 217 pruebas de Python y 166 de Jest (10 suites). Cuando el responsable de una fila no consta en las actas, figura «por asignar».

## Resumen

| Estado | Grupo 4 | Grupo 5 |
|---|---:|---:|
| Verificado | 9 | 18 |
| Justificado con evidencia | 2 | 1 |
| Corregido pendiente de verificar | 4 | 8 |
| Por corregir | 2 | 2 |
| Pendiente de decisión | 2 | 2 |
| **Total** | **19** | **31** |

## Grupo 4 · informe del 29/11 sobre `6169443` · acta del 30/11

| ID | Gravedad | Síntoma | Postura en el acta | Acción y evidencia | Responsable | Verificado | Estado |
|---|---|---|---|---|---|---|---|
| G4-G-01 | Grave | No se puede acreditar la revisión por otro integrante ni reproducir cada entrega. | Justificado | Existen las etiquetas `sprint-1` a `sprint-5` (`sprint-5` creada el 08/12 sobre `4af20f0`, último commit del 01/12) y la PR #30 como ejemplo de revisión. Falta que un integrante distinto del autor revise un cambio del Sprint Final y quede registrado con su SHA, por ejemplo en la ficha de cierre de la [verificación de la release](../entrega-final/Verificacion-de-la-release.md). Relacionado con G5-14. | Equipo | — | Por corregir |
| G4-G-02 | Grave | Una HU tiene estados distintos en la issue, la ficha y la wiki (p. ej. HU02). | Se modificará | [Índice del backlog](../Indice-backlog.md) y [wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Indice-del-backlog) alineados con las fichas, INVEST y las issues. HU02 preparada (#2 reabierta), HU09 absorbida por HU07 (#9 cerrada como duplicada), HU11, HU16, HU45 y HU47 terminadas (#11, #16, #56 y #58 cerradas). HU46 terminada (#57 cerrada y tarjeta en Done) tras verificar el tablero y los controles en Chromium en tamaños de móvil, tableta y escritorio sobre `bb736c4`. Suite sobre `700a84a`: 217 Python y 166 Jest superadas. | Equipo | 08/12 | Verificado |
| G4-G-03 | Grave | Se hicieron minijuegos y personalización con HU10, HU14 y HU15 pendientes. | Parcialmente justificado | La [decisión de alcance del equipo](../Indice-backlog.md#decisión-de-alcance-de-la-entrega-final) explica por qué se mantienen los minijuegos y la personalización y por qué HU10, HU14 y HU15 pasan a un incremento posterior. | Equipo | 08/12 | Justificado con evidencia |
| G4-M-01 | Moderado | Actas incompletas y duración irregular de los sprints. | Parcialmente justificado | Reviews, retrospectivas y plannings de S1–S5 reunidos en `docs/entrega-final/` (`596e762`, `1f6be7d`, `a6a6c8b`). Falta explicar por qué el Sprint 2 duró 18 días. | Por asignar | — | Corregido pendiente de verificar |
| G4-M-02 | Moderado | Estimación en días en lugar de puntos. | Justificado | El equipo mantiene los días. La [reflexión sobre estimaciones](../entrega-final/Reflexion-final-estimaciones-Sprints-1-a-5.md) explica la decisión (`65483cf`). | — | Acta 30/11 | Justificado con evidencia |
| G4-M-03 | Moderado | INVEST marca HU06 como independiente con siete dependencias. | Se mejorará | La I de HU06 queda como △. El [apartado 4.4 de INVEST](../Analisis-INVEST-Historias-de-Usuario.md#44-hu06-justificación-de-invest) distingue los datos necesarios para producir sesiones de la configuración opcional. En `73873c5` se comprobó que una asignatura o una tarea sin asignatura generan sesiones, y que sin datos o con solo un examen la semana queda sin sesiones. Pasaron 217 pruebas de Python. | Andrés | 09/12 | Verificado |
| G4-M-04 | Moderado | R10 mal clasificado, recuento de riesgos prioritarios incoherente, R9 sin plan. | Se mejorará | En [Gestión de riesgos](../entrega-final/Gestión%20de%20riesgos.md): R10 pasa a M, se añade P × C con escala 1–5, el plan cubre los cinco riesgos priorizados (nuevo 5.5 para R9 con señal, responsable y contingencia), la contingencia de R4 pasa a «evitar» y se corrige la numeración. Mismo cambio que G5-29 y G5-30. | Andrés | — | Corregido pendiente de verificar |
| G4-M-05 | Moderado | Lógica concentrada en `app.py` y consulta obsoleta en recordatorios. | Sin actuación acordada | Se hizo después: rutas repartidas en `backend/` y la consulta obsoleta eliminada. `test_recordatorios_sin_duplicados_y_aislados` comprueba un solo aviso, dentro del plazo y de la propia cuenta. Relacionado con G5-25. | — | Andrés · 08/12 | Verificado |
| G4-M-06 | Moderado | Importar la aplicación podía tocar la base de desarrollo. | Se mejorará | `tests/run_tests.py` crea una SQLite temporal antes de importar (`f45cf9d`). [tests/README.md](../../tests/README.md) registra el mismo SHA-256 de `todos.db` antes y después de tres ejecuciones. | — | Según tests/README | Verificado |
| G4-M-07 | Moderado | Requisitos no funcionales sin criterio medible. | Sin actuación acordada | Sin cambios. El equipo debe decidir si fija métrica y umbral o lo deja fuera de la entrega con motivo. | Equipo | — | Pendiente de decisión |
| G4-L-01 | Leve | Jest no ejecutaba los minijuegos. | Se atenderá | `npm run test:frontend` descubre los 10 archivos `*.test.js`, incluido `mini-games.test.js`. Mismo cambio que G5-19. | — | Andrés · 08/12 | Verificado |
| G4-L-02 | Leve | Se alternan nombres del producto. | Se atenderá | La interfaz se llama «StudyPlan» (`templates/index.html`, `login.html`) y los documentos «Planificador de Estudios». Falta decidir el nombre oficial. | Equipo | — | Pendiente de decisión |
| G4-L-03 | Leve | Las cifras de pruebas difieren entre documentos. | Se atenderá | [tests/README.md](../../tests/README.md#resultados-registrados) tiene ahora una tabla única con fecha, commit, comando, casos, aprobados y fallidos. Última fila: `de23032`, 08/12, 217 Python y 166 Jest. La memoria (apartado 4) enlaza a ella. Habrá que añadir la fila de la versión que se etiquete. Mismo trabajo que G5-20. | Andrés | — | Corregido pendiente de verificar |
| G4-L-04 | Leve | Clave de sesión en el código y depuración activada. | Se atenderá | La clave se lee de `FLASK_SECRET_KEY` y la depuración solo se activa con `FLASK_DEBUG=1` (`74b808c`). Mismo cambio que G5-07 y G5-09. | Andrés | Andrés · 08/12 | Verificado |
| G4-L-05 | Leve | La portada de la wiki no lleva a la documentación. | Se atenderá | Home enlaza sprints, HU, riesgos, pruebas y RTF. Corregidos el enlace al catálogo de HU (movido a `docs/entrega-final/`) y el de la reflexión sobre la estimación. En el repositorio se arreglan también 63 enlaces relativos rotos (issues del análisis INVEST y catálogo de HU en backlogs, guía y documentación técnica). Relacionado con G5-31. | Andrés | — | Corregido pendiente de verificar |
| G4-L-06 | Leve | Asignaturas duplicadas y nombres largos. | Se atenderá | 409 si el nombre ya existe en la cuenta y máximo de 100 caracteres al crear y renombrar. Pruebas `test_longitud_del_nombre_al_crear_y_renombrar_asignaturas` y `test_renombrar_no_duplica_ni_modifica_otros_campos_si_hay_conflicto`. Mismo cambio que G5-16. | — | Andrés · 08/12 | Verificado |
| G4-L-07 | Leve | Se recortaban los espacios de la contraseña. | Se atenderá | `backend/auth.py` usa la contraseña literal. Prueba `test_registro_y_login_respetan_los_espacios_de_la_contrasena`. Mismo cambio que G5-26. | — | Andrés · 08/12 | Verificado |
| G4-L-08 | Leve | #34 y #35 seguían abiertas. | Ya corregido | Cerradas el 08/12 con el commit y la prueba de cada una en el comentario. | Andrés | Andrés · 08/12 | Verificado |
| G4-L-09 | Leve | Muchos commits en una sola cuenta y en pocos días. | Se atenderá | Se resolverá con las fichas individuales del apartado 6 de la memoria. Mismo trabajo que G5-15. | Cada integrante | — | Por corregir |

## Grupo 5 · informe del 22/11 sobre `4e14f3a` · acta del 30/11 sobre `1654226`

| N.º | Gravedad | Síntoma | Postura en el acta | Acción y evidencia | Responsable | Verificado | Estado |
|---|---|---|---|---|---|---|---|
| G5-01 | Crítica | La sección de actividades falla. | Aceptada | Error de JavaScript corregido en `c3de7ba`; altas, ediciones y bajas comprobadas en Chromium según el acta. Falta repetir la prueba en el navegador sobre la versión candidata. | Por asignar | Acta 30/11 | Corregido pendiente de verificar |
| G5-02 | Importante | Fallan pruebas del backend. | Aceptada | Pasan las 217 pruebas de Python. | — | Andrés · 08/12 | Verificado |
| G5-03 | Importante | La prueba de tareas no ejecuta el módulo. | Aceptada | La prueba actual ejecuta el módulo y comprueba el alta y el cambio de asignatura. Pasan las 166 pruebas de Jest. | — | Andrés · 08/12 | Verificado |
| G5-04 | Importante | Borrar una asignatura deja referencias huérfanas. | Aceptada | El borrado devuelve 409 si la asignatura tiene exámenes (`test_borrar_asignatura_con_examen_devuelve_409_sin_cambios`) y conserva las tareas sin asignatura. Falta probarlo sobre una copia de una base antigua. | Por asignar | — | Corregido pendiente de verificar |
| G5-05 | Importante | HU12 pide prioridad en tareas. | Aceptada con matiz | README alineado: la prioridad es de las asignaturas, las tareas se ordenan por fecha y la de los To-Dos es solo visual (`c27d650`). | Andrés | Andrés · 08/12 | Verificado |
| G5-06 | Importante | HU03 pide la importancia del examen. | Justificada | HU04 absorbió HU03; el examen usa el objetivo semanal de su asignatura y la proximidad de la fecha (ficha de HU03). | — | Acta 30/11 | Justificado con evidencia |
| G5-07 | Importante | Clave de sesión pública. | Aceptada | Ver G4-L-04 (`74b808c`). La clave antigua no debe usarse en ningún servidor. | Andrés | Andrés · 08/12 | Verificado |
| G5-08 | Importante | El plan supera el objetivo de 95 min. | Aceptada con matiz | El PO debe decidir si el objetivo semanal es un mínimo o un tope. Después hay que repetir el ejemplo (7 días de 16:00 a 21:00, bloques de 60, descansos de 15) y un caso con déficit. | PO | — | Pendiente de decisión |
| G5-09 | Importante | Depuración activa al arrancar. | Aceptada con matiz | Ver G4-L-04 (`74b808c`). | Andrés | Andrés · 08/12 | Verificado |
| G5-10 | Importante | Rutas de la API sin documentar. | Aceptada | Añadidas preferencias, Sudoku y configuración de juegos al [manual de la API](../tecnica/04-API.md) (`c27d650`). Todas las rutas de `backend/` están documentadas. | Andrés | Andrés · 08/12 | Verificado |
| G5-11 | Importante | Retrospectiva del Sprint 3 vacía. | Aceptada | Completada el 29/11 y recogida en [Sprint retrospectives](../entrega-final/Sprint%20retrospectives.md). | — | Andrés · 08/12 | Verificado |
| G5-12 | Importante | Sprint 5 sin planificación ni backlog. | Aceptada | [Backlog del Sprint 5](../sprint-backlogs/Sprint-5-Backlog.md) y [Sprint plannings](../entrega-final/Sprint%20plannings.md). | — | Andrés · 08/12 | Verificado |
| G5-13 | Importante | La review del Sprint 4 mezcla entregas. | Aceptada con matiz | La memoria identifica qué parte de HU07 pasó del Sprint 4 al 5 (`eda82fc`). Falta que otro integrante compruebe la review del Sprint 4 contra la etiqueta `sprint-4`. | Por asignar | — | Corregido pendiente de verificar |
| G5-14 | Importante | Falta evidencia de la definición de terminado. | Aceptada con matiz | Ver G4-G-01: falta una revisión previa a integrar, acreditada en el Sprint Final. | Por asignar | — | Por corregir |
| G5-15 | Importante | Una cuenta concentra el 88 % de los commits. | Aceptada con matiz | Ver G4-L-09: fichas individuales en la memoria. | Cada integrante | — | Por corregir |
| G5-16 | Leve | Asignaturas duplicadas. | Aceptada con matiz | Ver G4-L-06. | — | Andrés · 08/12 | Verificado |
| G5-17 | Leve | El plan figura como «Próximamente» en Inicio. | Aceptada con matiz | La tarjeta muestra «Disponible» y abre el planificador (`c27d650`). | Andrés | Andrés · 08/12 | Verificado |
| G5-18 | Leve | HU19 no avisa de sesiones; falta la asignatura en el aviso. | Justificada (alcance) | El alcance vigente de HU19 son actividades, no sesiones. Para CA02, cada aviso muestra ahora su asignatura si la tiene (`eb3ecc7`, prueba `test_recordatorios_indican_la_asignatura_si_existe`). | Andrés | Andrés · 08/12 | Verificado |
| G5-19 | Leve | El script de Jest omite pruebas. | Aceptada | Ver G4-L-01. | — | Andrés · 08/12 | Verificado |
| G5-20 | Leve | Recuentos de pruebas desactualizados. | Aceptada | Ver G4-L-03. También se corrige la lista de suites de Jest (eran ocho; ahora diez). | Andrés | — | Corregido pendiente de verificar |
| G5-21 | Leve | Cuesta vincular pruebas con historias. | Aceptada con matiz | El [apartado 4 de la memoria](../entrega-final/04-Codigo-y-pruebas.md#trazabilidad-entre-historias-y-pruebas) tiene ahora una tabla HU → qué se comprueba → pruebas → resultado para las 21 historias entregadas. HU02 queda fuera hasta decidir su estado. | Andrés | — | Corregido pendiente de verificar |
| G5-22 | Leve | Tablas SQLite sin documentar. | Aceptada | Añadida `preferencias_estudio` al [manual de la base de datos](../tecnica/03-Base-de-datos.md): están las nueve tablas (`c27d650`). | Andrés | Andrés · 08/12 | Verificado |
| G5-23 | Leve | Ninguna issue cerrada. | Aceptada | El 08/12 hay 30 issues cerradas, cada una con su motivo. | — | Andrés · 08/12 | Verificado |
| G5-24 | Leve | El README omite HU03 y HU06. | Aceptada | README cita HU03 (absorbida en HU04) y HU06 (`c27d650`). | Andrés | Andrés · 08/12 | Verificado |
| G5-25 | Leve | Backend concentrado en un archivo. | Aceptada con matiz | Ver G4-M-05: blueprints en `backend/`. | — | Andrés · 08/12 | Verificado |
| G5-26 | Leve | Se recortan espacios de las contraseñas. | Aceptada | Ver G4-L-07. | — | Andrés · 08/12 | Verificado |
| G5-27 | Leve | Escudos de ESPN sin historia. | Aceptada | La función tiene documentación y pruebas, pero ninguna HU. El equipo debe decidir si se vincula al avatar (personalización visual) o se registra como mejora sin HU. | Equipo | — | Pendiente de decisión |
| G5-28 | Leve | Migraciones al arrancar. | Aceptada con matiz | `test_initialize_database_migra_columnas_ausentes` y `test_hu04_migracion_conserva_actividades_y_admite_examenes` parten de un esquema antiguo y comprueban que se conservan los datos. | — | Andrés · 08/12 | Verificado |
| G5-29 | Leve | Seguimiento de riesgos incompleto. | Aceptada con matiz | Ver G4-M-04. | Andrés | — | Corregido pendiente de verificar |
| G5-30 | Leve | Cifras de riesgos incoherentes. | Aceptada | Ver G4-M-04. | Andrés | — | Corregido pendiente de verificar |
| G5-31 | Leve | Portada y título del Sprint 2. | Aceptada con matiz | La página de la wiki pasa a llamarse «Sprint-2» y se actualizan los enlaces que apuntaban a «Sprint-2:» en la wiki y el repositorio. Ver G4-L-05. | Andrés | — | Corregido pendiente de verificar |
