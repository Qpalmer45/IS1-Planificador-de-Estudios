# Cómo resolver los 19 hallazgos de la RTF del Planificador

Guía de trabajo para el equipo de IS1. La [RTF recibida](Informe-RTF-Planificador-de-Estudios.pdf) evalúa el commit `6169443` y propone aceptar con modificaciones, sin nueva RTF. El [guion de defensa](Guion_defensa_RTF_Planificador.pdf) sirve para la reunión. Esta guía sirve para hacer las correcciones y dejar una prueba de cada una. Las acciones descritas están propuestas, pendientes de comprobar en la versión que las implemente.

## Acta y seguimiento del martes 1 de diciembre

**Uso.** El informe recibido ya documenta la inspección del 29 de noviembre. Este apartado recoge la presentación al equipo productor y los acuerdos del martes. Si se ratifica el dictamen anterior, anotar la ratificación y su fecha. Conservar el PDF recibido como referencia histórica.

**Durante la sesión.** El jefe de revisión abre y sigue la agenda. El productor presenta brevemente el Planificador y la versión revisada. Los revisores exponen los hallazgos y el productor aclara con evidencias. El registrador recoge el problema y el acuerdo. Para un desacuerdo, anotar qué falta comprobar. Dejar la implementación para después de la reunión.

**Sumario para completar al terminar** (extensión orientativa de una página, con el registro detallado como anexo).

| Campo | Registro de la sesión |
|---|---|
| Fecha prevista y horario efectivo | 01/12/2026 · inicio y fin por completar |
| Producto y versión examinada | Planificador de Estudios · informe sobre `6169443` |
| Asistentes efectivos y roles | Por completar |
| Hallazgos confirmados, matizados o pendientes | Por completar |
| Dictamen y motivo | El informe recibido propone aceptar con modificaciones sin nueva RTF. Registrar qué se acuerda el martes. |
| Responsable de verificar las correcciones | Por acordar |
| Firmas o constancia de conformidad de los asistentes | Por recoger al cierre |

**Registro de acuerdos.** Para cada punto, recoger qué se acepta o qué queda por comprobar. Completar las últimas columnas cuando exista evidencia de la corrección.

| ID | Acuerdo del martes | Responsable y fecha | Evidencia o commit | Verificación y estado |
|---|---|---|---|---|
| G-01 | | | | |
| G-02 | | | | |
| G-03 | | | | |
| M-01 | | | | |
| M-02 | | | | |
| M-03 | | | | |
| M-04 | | | | |
| M-05 | | | | |
| M-06 | | | | |
| M-07 | | | | |
| L-01 | | | | |
| L-02 | | | | |
| L-03 | | | | |
| L-04 | | | | |
| L-05 | | | | |
| L-06 | | | | |
| L-07 | | | | |
| L-08 | | | | |
| L-09 | | | | |

## Por dónde empezar

| Orden | Trabajo | Resultado para pasar al bloque siguiente |
|---|---|---|
| 1. En la reunión | G-01 a G-03 | Acordar revisión de cambios, fuente del backlog y prioridad del núcleo. Anotar persona y fecha para cada grave. |
| 2. Antes de tocar lógica | M-06, L-01, L-04 | Base temporal aislada, suites que se descubren automáticamente y configuración local documentada. |
| 3. Correcciones funcionales | M-05, L-06, L-07, L-08 | Casos de regresión y salida de pruebas vinculados al cambio. |
| 4. En el refinamiento y la retrospectiva | M-01 a M-04, M-07, L-09 | Actas contrastadas, historias verificables, riesgos y responsables. Puede avanzar en paralelo al bloque técnico. |
| 5. Antes de entregar | L-02, L-03, L-05 y comprobación final | Guías coherentes, evidencias accesibles y decisión de cierre por punto. |

**Preparación en Windows.** Desde la carpeta del repositorio, abre PowerShell y ejecuta:

```powershell
git status --short --branch
git fetch origin
git log -1 --oneline origin/main
```

Si hay trabajo local pendiente, consérvalo antes de actualizar. Con el árbol limpio y situado en `main`, usa `git pull --ff-only origin main`. Anota el commit de partida. Para las pruebas utiliza una copia de trabajo descartable hasta completar M-06. Sigue el [manual de instalación](tecnica/05-Manual-instalacion-y-uso.md) y la [guía de pruebas](../tests/README.md) para preparar las dependencias.

**Ficha para copiar en una issue o en el acta:** ID de la RTF · qué ocurre y en qué versión · persona asignada · fecha acordada · fichero o página · resultado esperado · commit o enlace · resultado observado y persona que lo comprobó. Utiliza la issue existente si ya cubre el problema. Deja como «pendiente de verificación» cualquier cambio cuya prueba aún no se haya hecho.

## Los tres graves que deben resolverse antes de entregar

### G-01 · Revisiones de cambios y líneas base

1. Abre la Definition of Done de los sprints 2 y 4, la [arquitectura](tecnica/02-Arquitectura-y-diseno.md) y la [PR #30](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/pull/30). Escribe qué revisión se prometió, cuál acredita esa PR y para qué cambios falta evidencia.
2. Acordad un flujo compatible con vuestra decisión sobre ramas. Para conservar literalmente una sola rama en el repositorio, podéis preparar el cambio en un fork y abrir una PR hacia `main`. Si el equipo acuerda revisión previa por otro medio, actualizad la DoD hacia adelante y acordad con los revisores si esa evidencia cierra el punto. Una revisión informal posterior no acredita el cumplimiento pasado.
3. Vincula la siguiente HU con su cambio, revisión por otro integrante, pruebas y commit integrado. Cuando aceptéis el sprint, anotad en el acta el hash y la etiqueta que lo identifica. Comprueba que apuntan al mismo commit mediante `git rev-list -n 1 nombre-de-la-etiqueta`. Para sprints anteriores etiqueta solo versiones identificables.
4. **Evidencia de cierre:** DoD vigente, ejemplo completo de revisión y acta con línea base reproducible. Un integrante distinto del autor debe poder localizar la versión entregada.

**Reconstrucción de las líneas base a 30/11/2026.** Las referencias de los cuatro primeros sprints identifican el estado de `main` al cierre según las fechas de las actas. La wiki conserva sus propias revisiones. Las issues se cuentan por fecha de apertura, incluso si se cerraron después. En un día compartido se asigna la actividad al sprint que termina.

| Sprint | Cierre | Etiqueta prevista | Referencia | Commits incorporados | Ediciones de wiki | Issues creadas | Trabajo registrado |
|---|---|---|---|---:|---:|---:|---|
| 1 | 02/10 | `sprint-1` | [6b052b8](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/6b052b8) | [5](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commits/6b052b8) | 0 | 20 | README, licencia y backlog inicial en las issues #1–#20. |
| 2 | 20/10 | `sprint-2` | [a61cbc3](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/a61cbc3) | [23](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/compare/6b052b8...a61cbc3) | 48 | 8 | Tecnologías, registro, sesión y To-Dos. |
| 3 | 03/11 | `sprint-3` | [c3c8539](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/c3c8539) | [9](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/compare/a61cbc3...c3c8539) | 27 | 6 | HU01 y HU23, pruebas de backend y frontend. |
| 4 | 17/11 | `sprint-4` | [bf8af39](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/bf8af39) | [17](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/compare/c3c8539...bf8af39) | 13 | 12 | Tareas, horario, dificultad, recordatorios y temario. |
| 5 | En curso | Pendiente de aceptación | [1184a6c](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/1184a6c) | [248](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/compare/bf8af39...1184a6c) | 21 | 9 | Corte provisional. Plan semanal, preferencias, accesibilidad, juegos, pruebas y documentación. |

**Seguimiento.** Publicar las etiquetas anotadas de los sprints 1–4 en los commits indicados y verificar sus destinos con `git ls-remote --tags origin`. Registrar la referencia del sprint 5 cuando se acepte el incremento. Para acreditar el control de cambios, configurar la protección de `main` con PR y aprobación de otro integrante y enlazar en el acta la primera revisión aprobada.

### G-02 · Una historia, un estado verificable

1. Empieza por HU02, HU16, HU11 y HU45–HU47. Abre en paralelo [índice](Indice-backlog.md), [fichas de HU](Historias-de-usuario.md), [INVEST](Analisis-INVEST-Historias-de-Usuario.md), wiki e issue. Registra para cada HU dónde discrepan.
2. Acordad una regla: la ficha en `docs/` recoge alcance y criterios, la issue recoge estado y evidencia, y la wiki enlaza. Si el índice conserva estados, asigna quién los actualiza al cerrar o reabrir una historia.
3. Decide el estado con el PO comprobando criterios y entrega. En HU02, que la issue esté cerrada no resuelve por sí solo la contradicción con «Preparada». Si faltan criterios, registra cuáles. Si están cubiertos, enlaza demostración o pruebas.
4. Extiende la comprobación al resto del índice y sustituye las copias desactualizadas por enlaces. **Cierre:** desde una HU elegida por otro compañero se llega a su estado, criterios y evidencia sin encontrar dos decisiones incompatibles.

### G-03 · Trabajo extra y funciones centrales pendientes

1. En la revisión del Sprint 5 compara selección inicial y entrega real. Identifica HU44–HU47, sus commits y el sprint que pueda acreditarse. Separa el plan original de las decisiones tomadas después.
2. Pide al PO que decida qué extras conservar, posponer o retirar. Registra la decisión y el coste de oportunidad. Una HU escrita acredita que la idea se describió, pero hace falta la decisión de prioridad.
3. Revisa HU10 (editar sesiones), HU14 (completarlas) y HU15 (replanificarlas). Propón HU14 antes de HU15 por su dependencia. Que el PO ordene HU10 y que el equipo seleccione lo que cabe en el próximo sprint.
4. **Cierre:** acta fechada, backlog ordenado y selección del próximo sprint. Añade el desvío de alcance al seguimiento de riesgos de M-04.

## Los siete moderados

### M-01 · Reconstruir las actas y registrar el avance

1. En la wiki abre los sprints 1–5. Para el primero distingue decisiones de preparación e incremento utilizable. En el segundo comprueba las fechas y explica la desviación de duración que se pueda acreditar.
2. Completa la retrospectiva del tercero y el acta del quinto con issues, commits y acuerdos identificables. Marca las reconstrucciones con su fecha actual. Deja «sin registro» donde falten datos.
3. Para el siguiente sprint anota objetivo, fechas, selección inicial, cambios acordados, entrega aceptada y una mejora con responsable. Guarda el trabajo pendiente a intervalos regulares para construir el burndown.
4. **Cierre:** el equipo puede reconstruir qué cambió y por qué. Los datos futuros de seguimiento se recogen durante el sprint.

### M-02 · Estimar de forma consistente

1. En el refinamiento selecciona una HU conocida como referencia. Acordad con el equipo y la asignatura si utilizaréis puntos. Conserva los días ya registrados como datos históricos.
2. Para cada nueva HU, aclara criterios y dependencias, votad individualmente mediante Planning Poker, escuchad los extremos y repetid la votación. Anota unidad, resultado y supuestos.
3. Al cerrar el sprint compara trabajo previsto y aceptado en la misma unidad. Si recogéis horas reales, mantenlas en otra columna. **Cierre:** una ficha estimada y una retrospectiva que utilice el resultado para ajustar la siguiente planificación.

### M-03 · Revisar INVEST empezando por HU06

1. Copia las siete relaciones de HU06 desde el índice. Para cada una pregunta si impide entregar una primera versión o solo aporta datos o reglas opcionales.
2. Revisa especialmente independencia y tamaño. Si el conjunto supera la capacidad disponible, plantea una primera entrega que genere un plan con tareas y disponibilidad y otra que incorpore reglas adicionales. Define un ejemplo observable para cada entrega.
3. Actualiza ficha, análisis INVEST, índice e issues relacionadas. **Cierre:** el equipo puede estimar y demostrar cada parte por separado o justificar con evidencias por qué mantiene una sola HU.

### M-04 · Corregir y utilizar el registro de riesgos

1. Abre la matriz de la wiki y recalcula R10 con su fila y columna. Corrige el nivel a M según la matriz citada en la revisión y unifica las referencias contradictorias al número de riesgos prioritarios.
2. Para R9 escribe señal de alerta, mitigación, responsable y contingencia. En R4 registra simplificar la arquitectura como reducción o evitación según qué riesgo permanezca.
3. Añade probabilidad, impacto y unidad. Para calcular exposición P × C define valores numéricos interpretables y conserva la clasificación cualitativa. Incorpora las desviaciones materializadas con fecha y evidencia.
4. **Cierre:** al final del sprint revisad qué riesgo cambió, qué señal se observó y qué decisión provocó. Adjunta la tabla al acta.

### M-05 · Corregir recordatorios antes de reorganizar el código

1. Trabaja después de aislar la BD en M-06. Abre `obtener_recordatorios` en [app.py](../app.py). Ya hay una consulta válida a `tareas_planificadas`; más abajo se consulta `tareas` y se silencia la excepción. Sustituir el nombre a ciegas puede duplicar avisos.
2. Añade un caso con una tarea próxima del usuario, otra fuera del intervalo y otra de un usuario distinto. Exige una sola aparición de la primera. Comprueba la consulta obsoleta y sus consumidores y elimina esa ruta redundante. Revisa por separado el bloque de exámenes.
3. Unifica imports y comprobación de sesión de HU19 conservando el contrato HTTP. Haz cambios pequeños. En [planificador.py](../planificador.py) toma casos de referencia antes de extraer reglas de `generar_semana`. Mide la complejidad con el mismo método antes y después. Agrupa rutas por módulos cuando estén protegidas por regresiones.
4. **Cierre:** mismo contrato y planes esperados, recordatorios sin duplicados y sin excepciones de esquema ocultas. Adjunta pruebas y comparación de complejidad.

### M-06 · Aislar la base y escribir un plan de pruebas

1. En `app.py` localiza `DATABASE`, `get_db` e `initialize_database`. Haz configurable la ruta y mueve la inicialización a un punto donde ya esté elegida la configuración. Conserva el arranque normal desde el manual.
2. En las pruebas crea una carpeta temporal por caso o conjunto aislado. Configura la ruta antes de importar o inicializar la aplicación. Comprueba que cada conexión usa ese fichero y ciérrala antes de limpiar la carpeta.
3. Desde una copia limpia, ejecuta la suite dos veces. Si existe `todos.db` de desarrollo, compara su hash antes y después con `Get-FileHash .\todos.db`; si no existe, verifica que las pruebas no lo crean.
4. En [tests/README.md](../tests/README.md) documenta nivel, requisito, técnica, datos y resultado esperado. Incluye un límite de fecha, una clase contigua y un caso de permisos. Registra cobertura con `python -m coverage run -m unittest discover -s tests -p "test_*.py"` y `python -m coverage report -m app.py planificador.py`, con coverage instalado en el entorno de desarrollo.
5. **Cierre:** dos ejecuciones independientes, base de desarrollo intacta y medición fechada. El 91 % del informe corresponde a la versión revisada.

### M-07 · Hacer verificables los requisitos no funcionales

1. Abre [Requisitos y alcance](tecnica/01-Requisitos-y-alcance.md), sección 4. Para cada requisito redacta actividad, condiciones, métrica, umbral y procedimiento.
2. Ejemplo para acordar con el PO: «Cuatro de cinco estudiantes nuevos generan su primer plan en menos de tres minutos sin ayuda». Para rendimiento fija volumen de tareas, entorno, número de repeticiones y umbral antes de medir.
3. Ejecuta el protocolo con datos registrados. **Cierre:** otra persona puede repetirlo y decidir si el requisito se cumple. Una cifra propuesta sigue pendiente hasta su aceptación y medición.

## Los nueve leves

### L-01 · Incluir la suite de minijuegos en Jest

1. En [package.json](../package.json) abre `scripts.test:frontend`. Conserva el arranque que carga Jest con módulos ES y `--runInBand`. Sustituye la enumeración manual por descubrimiento de los archivos `*.test.js` de `tests/`.
2. Ejecuta `npm run test:frontend -- --listTests` y después `npm run test:frontend`. **Cierre:** figura `mini-games.test.js` y se ejecutan sus cinco casos junto con las demás suites. Actualiza L-03.

### L-02 · Unificar la redacción

1. Busca `StudyPlan` y `vuestra aplicación` en las fichas, wiki y manuales. Confirma el nombre oficial con el equipo y corrige las menciones del producto y las frases dirigidas al autor.
2. Lee en voz alta los párrafos cambiados y conserva los criterios originales. **Cierre:** búsqueda final revisada y lectura por otro integrante.

### L-03 · Mantener una sola tabla de resultados

1. Compara [guía RTF](guia-revision-rtf.md), README de pruebas y requisitos. Busca recuentos de suites, pruebas y cobertura. Marca a qué versión pertenecen.
2. Tras M-06 y L-01 ejecuta las baterías y guarda en una tabla commit, fecha, comando, casos recogidos, aprobados y fallidos. Enlázala desde los demás documentos. **Cierre:** el recuento coincide con la salida guardada; conserva como históricos los del informe recibido.

### L-04 · Clave de sesión y modo de ejecución

1. En `app.py` reemplaza la clave fija por configuración externa. Define una clave exclusiva para pruebas y exige configuración propia en despliegue. Documenta en el manual el nombre de la variable y cómo establecerla sin publicar su valor.
2. Desactiva la depuración por defecto. Comprueba el arranque de desarrollo y el de despliegue con y sin configuración. Si la clave publicada se utilizó en un despliegue, sustitúyela allí y prevé que los usuarios tengan que iniciar sesión de nuevo.
3. **Cierre:** configuración de despliegue sin depuración, inicio controlado si falta la clave y pruebas de sesión en verde.

### L-05 · Hacer navegable la wiki

1. Edita Home y añade enlaces a backlog, sprints, riesgos, arquitectura, pruebas y RTF. Cuando el contenido canónico esté en `docs/`, enlaza ese archivo.
2. Pide a otro miembro que encuentre desde Home el Sprint 3 y la última evidencia de pruebas. **Cierre:** ambos recorridos funcionan y ningún enlace apunta a una copia obsoleta.

### L-06 · Validar asignaturas en alta y edición

1. Acuerda longitud máxima y equivalencia de nombres dentro de la misma cuenta. Determina el tratamiento de espacios y mayúsculas y aplica la misma regla al crear y renombrar.
2. Revisa los datos existentes antes de introducir una restricción de unicidad por usuario y nombre normalizado. Resuelve duplicados conservando tareas y referencias; acordad el tratamiento de los casos ambiguos antes de migrar. Controla también las altas concurrentes.
3. Prueba nombres de longitud máxima y máxima + 1, dos altas equivalentes del mismo usuario, un renombrado que colisione y el mismo nombre en dos cuentas distintas. **Cierre:** la API y la interfaz muestran un resultado consistente y la migración conserva las relaciones.

### L-07 · Conservar los espacios de las contraseñas

1. Localiza el tratamiento de `password` en registro y login de `app.py`. Valida el tipo y aplica las reglas acordadas al valor literal. Comprueba que la interfaz tampoco lo recorte.
2. Registra en pruebas una contraseña con espacios exteriores. Debe funcionar la cadena exacta y fallar la variante recortada. Prueba también una cuenta existente: los hashes antiguos no permiten reconstruir espacios descartados. Documenta cómo conservar el acceso con la contraseña efectiva anterior o recuperarlo.
3. **Cierre:** pruebas de registro y acceso para cuentas nuevas y anteriores sin registrar valores de contraseñas.

### L-08 · Cerrar las dos issues con evidencia

1. Abre [#34](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/34) y [#35](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/35). Localiza sus pruebas o añade la regresión concreta que falte.
2. Verifica 404 al editar una tarea inexistente y 400 cuando `completada` tiene tipo incorrecto. Confirma que el dato original queda intacto tras la petición inválida.
3. **Cierre:** comenta en cada issue el commit, el test y el resultado. Ciérrala si pasa; si falla, conserva el caso como reproducción y déjala abierta.

### L-09 · Hacer visible el reparto del trabajo

1. En la planificación asigna responsable y revisor a cada HU y registra también tareas de análisis, pruebas y documentación. Acuerda entregas intermedias con fecha.
2. En la retrospectiva compara lo acordado y lo realizado mediante issues, revisiones y entregas. Investiga bloqueos si el trabajo se acumula al final. **Cierre:** se puede explicar quién contribuyó y cómo se revisó el resultado. El número de commits es una señal parcial.

## Verificación final y entrega al revisor

1. Actualiza la copia de verificación al commit candidato. Con M-06 ya resuelto, ejecuta desde la raíz:
   
   ```powershell
   python -m unittest discover -s tests -p "test_*.py"
   npm run test:frontend
   git status --short
   git rev-parse HEAD
   ```
2. Revisa las salidas completas. Anota un fallo con su caso concreto y deja el punto abierto si sigue pendiente. Verifica enlaces de la wiki y recorre manualmente el alta de asignatura, login y recordatorios en una base de demostración.
3. Pasa por los 19 identificadores con el registro de seguimiento. En G-01, G-02 y G-03 enlaza respectivamente la revisión y etiqueta, la HU reconciliada y la decisión de alcance del PO.
4. Entrega al jefe de revisión el hash comprobado, el registro y los asuntos pendientes. La aceptación con modificaciones requiere evidencia de las correcciones acordadas; incorporar esta guía es el comienzo del seguimiento.
