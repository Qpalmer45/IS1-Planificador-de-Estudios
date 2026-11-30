# Acta de la reunión de Revisión Técnica Formal · Planificador de Estudios

| Campo | Detalle |
|---|---|
| Proyecto revisado | Planificador de Estudios |
| Producto | Aplicación web de planificación académica con Flask y SQLite, pruebas, historias de usuario y wiki |
| Informe de partida | RTF del 22/11/2026 sobre `4e14f3a` y la wiki del 17/11. Incluye 31 observaciones (1 crítica, 14 importantes y 16 leves). |
| Versión contrastada | Rama `main`, commit `1654226`, y wiki del 30/11/2026 |
| Fecha efectiva de la reunión | 30/11/2026 |
| Estado del acta | Borrador con verificaciones realizadas y acuerdos de seguimiento pendientes. |

## 1. Asistentes y roles

| Asistente | Grupo | Papel en la reunión |
|---|---|---|
| Antonio Bucciarelli Imbrondone | Grupo 6 | Representante del grupo revisado |
| Yong Sheng Zhou Zhou | Grupo 6 | Representante del grupo revisado |
| Iñigo Cueto Hernández | Grupo 5 | Revisor |
| Diego Bañares Díez | Grupo 5 | Revisor |

## 2. Agenda propuesta

1. Presentar el producto y las versiones examinadas.
2. Revisar las 31 observaciones y acordar la respuesta.
3. Confirmar las correcciones y asignar responsables y fechas.
4. Registrar la decisión sobre la aceptación.

## 3. Antecedentes para la reunión

### 3.1 Exposición del producto por el equipo revisado

El Planificador organiza asignaturas, actividades y horarios, genera un plan semanal y muestra recordatorios. La RTF inicial verificó la API y el aislamiento entre cuentas, y detectó un error de JavaScript que bloqueaba las actividades en el navegador. Se repitieron las pruebas en ambas versiones, se revisó la interfaz en Chromium y se contrastaron las historias y la wiki.

## 4. Observaciones y respuesta propuesta del equipo revisado

Se conservan la numeración y la gravedad del informe inicial. Las posturas están pendientes de ratificación.

| Posición propuesta | Qué significa en esta acta |
|---|---|
| Aceptada | Se confirma la observación original. |
| Aceptada con matiz | Se confirma con precisiones sobre su alcance. |
| Justificada | El requisito vigente explica la solución actual. |

### 4.1 Observación crítica

| Nº | Observación original | Posición propuesta | Motivo según la revisión | Estado y siguiente paso |
|---|---|---|---|---|
| 1 | La sección de actividades falla. | Aceptada | `c3de7ba` corrigió el error de JavaScript. Altas, ediciones y bajas comprobadas en Chromium. | Validar el cierre. |

### 4.2 Observaciones importantes

| Nº | Observación original | Posición propuesta | Motivo según la revisión | Estado y siguiente paso |
|---|---|---|---|---|
| 2 | Fallan pruebas del backend. | Aceptada | Antes hubo seis fallos y un error. Ahora pasan las 203 pruebas. | Validar el cierre. |
| 3 | La prueba de tareas no ejecuta el módulo. | Aceptada | La prueba actual lo ejecuta y comprueba el alta y el cambio de asignatura. | Validar el cierre. |
| 4 | Borrar asignaturas deja referencias huérfanas. | Aceptada | Tareas y exámenes conservan referencias inválidas. El examen requiere asignatura. | Acordar el borrado y corregir los datos existentes. |
| 5 | HU12 pide prioridad en tareas. | Aceptada con matiz | HU12 prioriza asignaturas. Las actividades se ordenan por fecha y los To-Dos tienen prioridad visual. | Alinear el README. |
| 6 | HU03 pide indicar la importancia del examen. | Justificada | HU04 absorbió HU03. El examen toma el objetivo de su asignatura. | Ratificar el cambio. |
| 7 | Clave de sesión pública. | Aceptada | El código mantiene una clave fija. | Configurarla por entorno y rotarla si se usó. |
| 8 | El plan supera el objetivo de 95 min. | Aceptada con matiz | Para una asignatura, con 7 días de 16:00 a 21:00, bloques de 60 min y descansos de 15 min, pasa de 28 h a 27 h 35 min. HU06 permite repartir el sobrante. | Acordar si el objetivo es mínimo o límite y repetir la prueba. |
| 9 | Depuración activa al arrancar. | Aceptada con matiz | `python app.py` activa la depuración. Escucha en local por defecto. | Desactivarla por defecto y comprobar el arranque. |
| 10 | Rutas de la API sin documentar. | Aceptada | Las rutas señaladas ya figuran en el manual. | Añadir preferencias y minijuegos. |
| 11 | Retrospectiva del sprint 3 vacía. | Aceptada | Completada el 29/11. | Validar el cierre. |
| 12 | Sprint 5 sin planificación ni backlog. | Aceptada | La wiki ya recoge objetivo, planificación e historias. | Registrar la fecha y validar el cierre. |
| 13 | La review del sprint 4 mezcla entregas. | Aceptada con matiz | Hubo 119 commits posteriores. El cierre ya incluía prioridad y dificultad de asignaturas. | Precisar qué se entregó en cada momento. |
| 14 | Falta evidencia de la definición de terminado. | Aceptada con matiz | Hay pruebas, etiquetas de cierre y un ejemplo en la PR 30. | Acreditar la revisión previa a la integración. |
| 15 | Una cuenta concentra el 88 % de los commits. | Aceptada con matiz | El autor principal pasa de 153/173 a 232/306 commits. | Registrar aportaciones de análisis, pruebas, documentación y revisión. |

### 4.3 Observaciones leves

| Nº | Observación original | Posición propuesta | Motivo según la revisión | Estado y siguiente paso |
|---|---|---|---|---|
| 16 | Asignaturas duplicadas. | Aceptada con matiz | Se confirmaron dos altas con el mismo nombre. | Acordar y probar la regla por cuenta. |
| 17 | El plan figura como «Próximamente». | Aceptada con matiz | La pestaña funciona y la tarjeta conserva el texto anterior. | Actualizar Inicio. |
| 18 | HU19 omite avisos de sesiones. | Justificada | La ficha vigente limita los avisos a actividades. | Ratificar el alcance y verificar la asignatura que pide CA02. |
| 19 | El script omite pruebas de avatares. | Aceptada | Ya las incluye. Quedan fuera cinco pruebas de minijuegos. | Añadirlas al script. |
| 20 | El comando de Python omite el planificador. | Aceptada | Las guías ya usan `test_*.py`. | Actualizar los recuentos de Jest. |
| 21 | Pruebas difíciles de vincular a historias. | Aceptada con matiz | La trazabilidad es parcial. | Enlazar pruebas con criterios de aceptación. |
| 22 | Tablas SQLite sin documentar. | Aceptada | El manual cubre ocho de nueve. | Añadir `preferencias_estudio`. |
| 23 | Ninguna issue cerrada. | Aceptada | El 30/11 figuraban 27 cerradas. | Validar el cierre. |
| 24 | El README omite HU03 y HU06. | Aceptada | Ambas siguen ausentes del resumen. | Documentar HU03–HU04 y HU06. |
| 25 | Backend concentrado en un archivo. | Aceptada con matiz | `app.py` concentra las rutas. El motor semanal tiene módulo propio. | Valorar la separación de responsabilidades. |
| 26 | Se recortan espacios de contraseñas. | Aceptada | Registro y acceso recortan espacios exteriores. | Acordar y probar la regla. |
| 27 | Escudos de ESPN sin historia. | Aceptada | Hay documentación y pruebas. | Vincular la función a una historia. |
| 28 | Migraciones al arrancar. | Aceptada con matiz | La importación inicializa o migra la base. | Verificar la migración con una base antigua. |
| 29 | Seguimiento de riesgos incompleto. | Aceptada con matiz | La retrospectiva del sprint 3 aporta evidencia parcial. | Registrar decisiones y responsables por sprint. |
| 30 | Cifras de riesgos incoherentes. | Aceptada | La lista y el plan usan recuentos distintos. | Unificar las cifras. |
| 31 | Portada y título del sprint 2. | Aceptada con matiz | La portada ya enlaza el backlog. | Revisar accesos y puntuación del título. |

### 4.4 Aclaraciones sobre las historias de usuario

Los cambios en HU12, HU03 y HU19 explican los puntos 5, 6 y 18. Para el punto 8, acordar un ejemplo común a HU13 y HU06 que precise el reparto del tiempo sobrante y cómo se muestra.

## 5. Acciones propuestas para acuerdo y seguimiento

| Puntos | Acción propuesta | Evidencia para verificar el cierre |
|---|---|---|
| 4 | Definir el borrado y corregir datos existentes. | Tareas y exámenes válidos tras el borrado. |
| 7 y 9 | Corregir la configuración de sesiones y depuración. | Arranque y sesiones verificados. |
| 8 | Fijar el criterio del objetivo semanal. | Prueba de 95 min con resultado acordado. |
| 5, 6, 16 y 18 | Ratificar requisitos y resolver los duplicados. | README y pruebas acordes a los requisitos. |
| 10, 17, 19–22 y 24 | Completar documentación, pruebas y textos. | Rutas, tablas, suites y criterios comprobados. |
| 13–15, 27 y 29–31 | Completar la documentación del proyecto. | Entregas, revisiones y decisiones localizables. |
| 25 y 28 | Valorar la modularización y verificar migraciones. | Datos conservados tras migrar. |
| 26 | Definir el tratamiento de espacios. | Registro y acceso comprobados. |

Responsables y fechas pendientes de acuerdo.

## 6. Informe sumario

| Postura propuesta | Cantidad | Observaciones |
|---|---:|---|
| Aceptada | 16 | 1, 2, 3, 4, 7, 10, 11, 12, 19, 20, 22, 23, 24, 26, 27, 30 |
| Aceptada con matiz | 13 | 5, 8, 9, 13, 14, 15, 16, 17, 21, 25, 28, 29, 31 |
| Justificada | 2 | 6, 18 |

La RTF inicial propuso rechazar la versión del 22/11. El contraste del 30/11 confirmó la corrección del bloqueo de la interfaz y de los fallos del backend. Para la aceptación quedan pendientes el borrado de asignaturas, la configuración de sesiones y depuración, y el criterio del plan semanal.

**Referencias de contraste**

- [Versión original](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/tree/4e14f3a) · [Versión verificada](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/tree/1654226) · [Corrección de actividades](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c3de7ba)
- [Historias de usuario](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/1654226/docs/Historias-de-usuario.md) · [Motor semanal](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/1654226/planificador.py) · [Pruebas de objetivos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/1654226/tests/test_objetivos_semanales.py)
- [Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki) · [Cierre del sprint 4](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/tree/sprint-4)

## 7. Decisión final

- [ ] Se acepta.
- [x] Se acepta con cambios y verificación posterior.
- [ ] Se requiere una nueva revisión antes de la aceptación.

## 8. Registro de revisión y firmas

| Nombre | Rol | Firma |
|---|---|---|
| Antonio Bucciarelli Imbrondone | Representante del grupo revisado | |
| Yong Sheng Zhou Zhou | Representante del grupo revisado | |
| Iñigo Cueto Hernández | Revisor | |
| Diego Bañares Díez | Revisor | |
