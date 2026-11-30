# Guía de correcciones de la RTF del Planificador de Estudios

Esta guía parte del acta de 31 observaciones sobre la revisión del 22/11/2026. Los números que aparecen abajo corresponden a esa acta. La guía de los 19 hallazgos del repositorio sirve de apoyo en los puntos que coinciden. La última base comprobada fue [main en a281705](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/tree/a281705), con 209 pruebas de Python y 166 de Jest en 10 suites.

## 1. Preparar la rama y comprobar la base

Desde un árbol de trabajo limpio, actualizar las referencias, crear una rama desde el último `main` y anotar el hash de partida.

```bash
git status --short --branch
git fetch origin
git switch -c fix/rtf-planificador origin/main
git rev-parse HEAD
```

Instalar las dependencias según el [manual del proyecto](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/a281705/docs/tecnica/05-Manual-instalacion-y-uso.md). Ejecutar las suites sobre una copia de trabajo con una base de pruebas. La aplicación inicializa SQLite al importar `app.py`.

```bash
python -m unittest discover -s tests -p "test_*.py"
npm run test:frontend
```

En el acta, registrar como verificados los puntos **1–3, 11–12, 16 y 23** si la nueva base mantiene la evidencia anterior. Para **19**, el commit [36a2f93](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/36a2f93) ya añadió descubrimiento automático de Jest. Para **20**, el comando de Python ya cubre todos los módulos. Actualizar las cifras de Jest en el paso 7. Para **17**, distinguir el rótulo ya retirado del menú y la tarjeta de Inicio que aún lo muestra.

## 2. Configurar sesiones y arranque · puntos 7 y 9

1. En `app.py`, leer la clave de sesión de la configuración del entorno. Configurar una clave específica en las pruebas y comprobar que el despliegue falla con un mensaje claro si falta su clave.
2. Desactivar la depuración en el arranque normal. Documentar en `docs/tecnica/05-Manual-instalacion-y-uso.md` cómo configurar la variable y cómo arrancar.
3. Verificar registro, inicio y cierre de sesión con la configuración de prueba, y el arranque en modo normal. Si alguna instancia utilizó la clave publicada, rotarla en esa instancia y verificar que admite nuevos inicios de sesión.

**Commit sugerido** · `fix: configurar sesiones por entorno y desactivar la depuración`

## 3. Corregir el borrado de asignaturas · puntos 4 y 28

**Regla propuesta para ratificar.** Conservar tareas y entregas como «Sin asignatura». Si la materia tiene exámenes, pedir que se reasignen o eliminen expresamente antes de borrar la materia.

1. Precisar la regla en **HU01/CA03** de `docs/Historias-de-usuario.md` y vincularla con **HU04/CA01–CA02**. HU04 permite tareas y entregas sin materia y exige una materia propia para los exámenes.
2. En `app.py`, aplicar la comprobación de propiedad, la política de exámenes, la desvinculación y el borrado en una sola transacción. Mostrar en la interfaz de asignaturas el mensaje que permite resolver un borrado bloqueado.
3. Buscar referencias huérfanas existentes en una copia de la base. Desvincular tareas y entregas y preservar los datos de los exámenes hasta que su dueño pueda reasignarlos. Documentar el procedimiento en los manuales de API y SQLite.
4. Probar en `tests/test_app.py` el borrado bloqueado sin cambios parciales, el borrado tras reasignar el examen, la conservación de tareas y entregas y el aislamiento entre cuentas. Ejecutar la migración dos veces sobre una base anterior con datos y comprobar que el segundo intento conserva el mismo resultado.

**Commit sugerido** · `fix: conservar la integridad al borrar asignaturas`

## 4. Aclarar el objetivo semanal · punto 8

1. Repetir el caso de una sola asignatura con objetivo de 95 minutos, siete días de 16:00 a 21:00, bloques de 60 minutos y descansos de 15. El resultado observado fue 27 h 35 min.
2. Acordar el resultado esperado. **Si el objetivo es una reserva**, precisar en HU13 que el total puede superarlo y en HU06 cómo se reparte el sobrante cuando hay una sola materia. En `static/plan.js`, distinguir objetivo, tiempo asignado y tiempo adicional. **Si es un tope**, actualizar HU06/CA02 y HU13 y ajustar `planificador.py` para excluir del reparto adicional a las materias que hayan alcanzado su límite.
3. Añadir el caso de 95 minutos a `tests/test_objetivos_semanales.py` con el total acordado. Comprobar también una semana con disponibilidad inferior al objetivo y el déficit que muestra la interfaz. Si cambia el motor, verificar el reparto entre varias materias, las actividades con plazo y las materias con objetivo 0.

**Commit sugerido** · `fix: aplicar la regla acordada para el objetivo semanal`

## 5. Acordar los espacios en contraseñas · punto 26

1. Si el equipo acuerda respetar los espacios, precisar la política en **HU20** y enlazar desde **HU21** la evidencia de acceso. Las cuentas antiguas deben poder seguir usando la contraseña efectiva que quedó registrada.
2. Revisar el registro y el acceso en `app.py`, `templates/registro.html` y `templates/login.html`. Aplicar la política sobre el valor literal en ambos flujos. Si se conserva alguna tolerancia de acceso antigua, limitarla a las cuentas identificadas como anteriores al cambio.
3. Probar que una cuenta nueva con espacios admite su contraseña exacta y rechaza la versión recortada. Probar además que una cuenta anterior puede acceder con su contraseña efectiva.

**Commit sugerido** · `fix: respetar los espacios en las contraseñas nuevas`

## 6. Completar Inicio y los recordatorios · puntos 17 y 18

- **Tarjeta del plan.** En `templates/index.html`, actualizar la tarjeta «Plan de estudio automático» de Inicio y verificar en un navegador que su botón abre el plan. Commit sugerido · `fix: actualizar la tarjeta del plan semanal en Inicio`.
- **Asignatura en los avisos.** En `app.py`, devolver la asignatura en los recordatorios cuando exista y pertenezca a la cuenta. Mostrarla en Inicio y describir el campo en `docs/tecnica/04-API.md`. Probar tarea, entrega, examen y actividad sin asignatura. Vincular la prueba a **HU19/CA02** y ratificar en el acta el alcance vigente de HU19. Commit sugerido · `fix: mostrar la asignatura en los recordatorios`.

## 7. Actualizar README, manuales y evidencias · puntos 5, 6, 10 y 19–24

| Archivo | Cambio |
|---|---|
| `README.md` | Quitar «y tarea» de la descripción de HU12. Distinguir la prioridad de asignaturas, la fecha límite de las actividades y la prioridad visual de los To-Dos. Indicar que HU03 está integrada en HU04 y resumir la generación semanal de HU06. |
| `docs/tecnica/04-API.md` | Comparar las rutas de `app.py` con el manual y añadir preferencias de estudio, Sudoku y configuración de juegos. Indicar métodos, datos y respuestas según el código. |
| `docs/tecnica/03-Base-de-datos.md` | Añadir `preferencias_estudio` y contrastar el esquema documentado con una base nueva. |
| `tests/README.md` y `docs/guia-revision-rtf.md` | Registrar fecha, versión, comando y resultados de Python y Jest. Mantener una referencia común para las cifras. |
| `docs/Historias-de-usuario.md` | Enlazar cada criterio revisado con su caso de prueba. Identificar criterios con evidencia pendiente, especialmente si la ficha ya indica que la historia está terminada. |

Confirmar en el acta la relación HU03–HU04. Añadir la evidencia de nombres duplicados, minijuegos e issues cerradas sin repetir las correcciones ya integradas. Usar dos commits de documentación si ayuda a revisar por separado los manuales y la trazabilidad de pruebas.

## 8. Completar la wiki y el seguimiento del equipo · puntos 13–15, 25, 27 y 29–31

- **Sprint 4.** Contrastar la review con la etiqueta `sprint-4` y distinguir qué estaba disponible en el cierre y qué llegó después. En HU12 indicar que la dificultad y la prioridad corresponden a asignaturas.
- **Revisiones y aportaciones.** Enlazar cada revisión real con los cambios y pruebas correspondientes. La PR #30 fue retirada y carece de revisiones registradas. Para el reparto del trabajo, recoger también evidencias de análisis, pruebas y documentación.
- **Escudos de ESPN.** Registrar en el backlog la historia o el criterio acordado, con su finalidad, prioridad y pruebas existentes.
- **Riesgos y navegación.** Hacer coincidir la lista priorizada de riesgos con el plan que acuerde el equipo. Anotar cambios por sprint, decisiones y responsables con evidencia. Actualizar la portada y corregir el título de Sprint 2 y sus enlaces.
- **Organización del backend.** Dejar por escrito qué responsabilidades de `app.py` tendría sentido extraer y qué pruebas protegen esas rutas. El punto 25 del acta pide esta valoración.

La wiki tiene su propio historial Git. Enlazar sus cambios desde el PR del código y conservar en el acta la evidencia de cada punto.

## 9. Verificar y abrir el pull request

1. Ejecutar de nuevo las suites completas. Probar la migración con datos anteriores y recorrer en Chromium los cambios de Inicio, borrado y acceso que se hayan incluido.
2. Revisar el diff y el historial contra `origin/main`. Confirmar que el contrato documentado coincide con las respuestas de la API y con la interfaz.
3. Abrir un PR a `main` con el título **«Corregir hallazgos de la RTF del Planificador de Estudios»**. Indicar qué puntos cubre, la regla acordada para cada caso relevante, sus pruebas y los asuntos pendientes de decisión o evidencia.
4. Pedir la revisión de otro integrante. Tras la integración, añadir al acta el enlace al PR, el commit integrado y la evidencia de cierre. Registrar el dictamen cuando las personas asistentes lo ratifiquen.

| Punto del acta | Acuerdo o cambio | Commit o enlace | Prueba y resultado | Estado |
|---|---|---|---|---|
| 17 | Actualizar el rótulo de la tarjeta de Inicio | Por completar | Abrir Inicio y acceder al plan desde la tarjeta | Pendiente de implementación |
