# Seguimiento de HU07 del Sprint 4 al Sprint 5: calendario semanal

**Memoria de Ingeniería del Software I · Grupo 6 · Evidencia para los apartados 2.3–2.5 (revisión y planificación)**

Un alumno registra que los martes tiene clase por la tarde. Con ese dato, el planificador ya sabe cuándo está ocupado. Para responder a la pregunta que da sentido a la aplicación —«¿cuándo estudio esta semana?»— todavía tiene que encontrar huecos, repartir las horas entre asignaturas y mostrar el resultado. Esa diferencia explica por qué el horario de clases y el calendario de estudio, aunque se parezcan en pantalla, tuvieron cierres distintos.

## Qué quedó pendiente al terminar el Sprint 4

El Sprint 4 reunió seis historias. Dos de ellas afectaban directamente al horario. HU05 permitía registrar las clases y HU07 debía presentar el calendario semanal. La primera tenía una comprobación independiente: guardar un horario de clases y evitar solapamientos. En la segunda, dibujar los siete días solo resolvía la presentación. Para mostrar una sesión hacían falta la asignatura, el día y la franja que debía producir el motor de planificación de HU06.

Al revisar el alcance, el dato decisivo está en la planificación siguiente: el Sprint 5 recoge expresamente HU07 como pendiente del sprint anterior. Por eso HU07 figura entre los compromisos del Sprint 4 y su resultado se contabiliza en el 5. La dependencia con HU06 ayuda a entender el trabajo que faltaba. Las fuentes permiten identificarla, pero no determinar cuánto tiempo consumió ni si fue la única causa del traslado. [Backlog del Sprint 4](../sprint-backlogs/Sprint-4-Backlog.md) · [Registro del Sprint 5 en la wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-5)

## Qué cambió en el Sprint 5

El siguiente sprint reunió tres piezas que el usuario necesita en una misma operación. HU13 aportó el objetivo semanal de cada asignatura, HU06 distribuyó las sesiones y HU07 presentó el resultado. La review recoge el reparto según los objetivos y las circunstancias de la semana, el aviso de déficit cuando falta tiempo y la conservación de la vista previa en el navegador. [Backlog y review del Sprint 5](../sprint-backlogs/Sprint-5-Backlog.md)

| Situación del alumno | Comportamiento que permite valorar el incremento |
|---|---|
| Tiene una clase dentro de su franja habitual de estudio. | El reparto respeta la clase y evita superponer dos sesiones. |
| Pide más horas de las que caben en la semana. | El plan comunica el déficit. Así el alumno puede distinguir entre las horas que solicitó y las que realmente tienen hueco. |
| Genera el plan y vuelve a abrirlo en el mismo navegador. | Recupera los parámetros y la vista semanal. La pantalla conserva una propuesta de estudio; no registra si el alumno completó cada sesión. |

El último punto delimita el alcance de la entrega. Ver dos horas de una asignatura en el calendario permite afirmar que están **planificadas**. Para contarlas como **estudiadas** haría falta registrar la realización de las sesiones. Esa estadística pertenece a HU18, que quedó fuera de la entrega. [Alcance de HU18](HU-fuera-de-la-entrega.md)

## Cómo comprobar el resultado en el repositorio

Hay dos fallos diferentes que podrían pasar inadvertidos en una demostración rápida. El calendario podría tener buen aspecto y contener sesiones incompatibles con las clases. También podría recibir un reparto correcto y perderlo al recargar la página. El proyecto conserva pruebas para ambos casos.

- **Reparto de horas.** En la suite del backend, `test_no_hay_solapamientos_con_clases_ni_sesiones` comprueba la compatibilidad de las franjas. `test_falta_de_huecos_comunica_deficit` cubre una semana en la que la disponibilidad resulta insuficiente. [Pruebas de reparto](../../tests/test_reparto_horas.py)
- **Vista semanal.** La suite del frontend contiene casos para pintar los siete días, recuperar el horario al refrescar y conservar la propuesta anterior si falla una regeneración. Son comportamientos que el usuario puede distinguir directamente al utilizar el calendario. [Pruebas de la vista del plan](../../tests/plan.test.js)

## Conclusión para la memoria

HU07 muestra por qué conviene leer juntos el planning y la review. El primero conserva lo que el equipo esperaba entregar; la segunda permite explicar qué llegó a manos del usuario. Si se consultara únicamente el backlog del Sprint 4, se podría adelantar un sprint la entrega del calendario. Si solo se consultara el Sprint 5, desaparecería el compromiso anterior y no se entendería qué hubo que retomar.

Para una historia semejante, el criterio de aceptación más informativo sería describir una semana concreta con una clase, un objetivo de estudio y menos huecos de los necesarios. Ese único escenario obliga a acordar qué calcula el motor, qué enseña la pantalla y cómo se explica al alumno lo que queda sin planificar. Es la lección de este caso para futuras planificaciones.
