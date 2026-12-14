# Sprint Backlogs

Recopilación alineada con el [apartado 2.7 de la Memoria Final](Memoria%20Final.md#27-sprint-backlog). Las páginas de la wiki enlazadas conservan el registro de cada sprint.

## Sprint 1 — Sprint Backlog
**Proyecto:** Planificador de Estudios · IS1, UCM · **Equipo:** Grupo 6<br>
**Repositorio:** [main](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios) · **Tablero:** To Do → In Progress → In Review → Completed<br>
**Estimación:** días de esfuerzo orientativos (no puntos de historia). **Responsabilidad:** equipo de desarrollo; la asignación individual se registra en la issue correspondiente.<br>


> Las tablas separan el alcance seleccionado, su desglose y la comprobación prevista. Las evidencias de cierre se refieren a los artefactos disponibles, no a una certificación de que cada tarea se ejecutó exactamente en el día indicado.

### Datos y correspondencia con la Wiki
**Periodo:** 18/09/2026–02/10/2026 (dos semanas). **Denominación de la Wiki:** «Diseño y Definición del Backlog. Historias de usuario». [Sprint 1 en la Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-1).

La página de este sprint indica expresamente que **no hubo Sprint Backlog funcional**, porque la finalidad era elaborar las historias de usuario que se seleccionarían en los sprints siguientes. Por tanto, las tareas S1-01 a S1-07 de este documento forman un **desglose de gestión del propio sprint**, no historias funcionales comprometidas entonces ni una lista original de la Wiki. Se respetan los objetivos de esa página: redactar HU e Issues, configurar GitHub Projects y comenzar README, licencia y documentación.

La review registra que se completaron la planificación inicial y el tablero. La retrospectiva comenta que la comunicación mediante conversaciones breves y chat funcionó, pero el trabajo se concentró excesivamente en la segunda mitad de las dos semanas. **Mejora para el Sprint 2:** repartir antes las tareas y hacer seguimiento más frecuente.

### Objetivo del Sprint
Dejar preparado un producto realizable y un flujo de trabajo compartido: alcance inicial del planificador, historias de usuario verificables, tecnologías, repositorio y tablero para comenzar la construcción del MVP.

### Selección y alcance
Desglose operativo del trabajo del primer sprint, no un Sprint Backlog funcional formal. Las historias funcionales aún no se consideran entregadas solo por estar especificadas; HU20, HU21 y HU27 se preparan para implementarse en el Sprint 2. Criterio de éxito: backlog inicial priorizado, equipo alineado en la tecnología y proyecto organizado en GitHub.

### Trabajo comprometido
| ID | Elemento de trabajo | Desglose de tareas técnicas/documentales | Esfuerzo | Criterio de verificación |
|---|---|---|---:|---|
| S1-01 | Visión y alcance | Definir problema, usuarios, objetivos y primera versión; identificar restricciones | 1 d | README con alcance y objetivos coherentes |
| S1-02 | Product Backlog | Escribir HU en formato «como/quiero/para», valor, estimación y criterios de aceptación; ordenar por valor | 2 d | Issues consultables y priorizadas |
| S1-03 | Revisión de HU | Revisar INVEST, detectar solapes y dependencias; establecer HU básicas de acceso y tareas | 1 d | Criterios observables y lista de dependencias |
| S1-04 | Tecnología y arquitectura | Decidir Flask/Python + HTML/CSS/JavaScript + SQLite; describir comunicación HTTP/JSON | 1 d | Decisión documentada y organización de carpetas |
| S1-05 | Repositorio y proceso | Preparar `main`, README, Issues y tablero con columnas acordadas | 1 d | Repositorio navegable y flujo de seguimiento |
| S1-06 | Prototipo de interfaz | Bosquejar inicio de sesión, registro y lista de To-Dos; detectar campos necesarios | 1 d | Estructura suficiente para iniciar Sprint 2 |
| S1-07 | Calidad de partida | Definir definición de terminado: código, criterios de aceptación, pruebas, revisión y documentación | 0,5 d | Checklist de calidad reutilizable |

**Carga de referencia:** 7,5 días-esfuerzo distribuidos entre integrantes; no equivale a duración calendario del sprint.

### Dependencias y orden
1. Definir visión y alcance antes de cerrar las HU.
2. Priorizar historias antes de seleccionar incrementos funcionales.
3. Decidir arquitectura antes de implementar endpoints.
4. Tener tablero e Issues operativos para seguir los cambios en el siguiente sprint.

### Seguimiento
| Momento | Columna y actividad | Evidencia esperada |
|---|---|---|
| Inicio | To Do: alcance, backlog, tecnología, repositorio | README inicial, issues |
| Durante | In Progress: refinamiento, validación INVEST y prototipos | Actualizaciones documentadas |
| Revisión | In Review: detectar ambigüedades, duplicados y estimaciones incoherentes | Fichas contrastadas |
| Cierre | Completed para artefactos aprobados; lo funcional pasa al Sprint 2 | Selección de HU20/HU21/HU27 |

### Definición de terminado aplicada
- Historias identificables, entendibles y con criterios de aceptación comprobables.
- Valor y estimación presentes en las fichas; dependencias críticas visibles.
- Repositorio y tablero accesibles; decisiones técnicas coherentes con el producto.
- Elementos no implementados siguen en Product Backlog: no marcar como funcional una maqueta.

### Riesgos y tratamiento
| Riesgo | Efecto | Respuesta |
|---|---|---|
| Backlog demasiado grande | Pérdida de foco | Escoger MVP pequeño y ordenar por valor |
| Solapamiento de HU | Doble trabajo | Revisar INVEST y relaciones |
| Cambio de stack | Retrabajo | Fijar stack mínimo y justificarlo |
| Plan sin pruebas | Defectos tardíos | Adoptar DoD desde el inicio |

### Revisión del incremento y transición
**Resultado de etapa:** base del proyecto y backlog inicial definidos; el siguiente incremento se centra en cuentas y To-Dos. **No se contabiliza ninguna HU de negocio como implementada en este sprint.**

**Acciones para Sprint 2:** iniciar estructura Flask, tablas de usuarios y To-Dos, formularios de registro/login y CRUD de notas rápidas. Consultar [README](../../README.md) y [HU20](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/20), [HU21](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/22), [HU27](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/29).

## Sprint 2 — Sprint Backlog

**Periodo:** 02/10/2026–20/10/2026 · **Estado:** Finalizado<br>
**Estimación:** días de esfuerzo orientativos (no puntos de historia). **Responsabilidad:** equipo de desarrollo; la asignación individual se registra en la issue correspondiente.<br>


> Las tablas separan el alcance seleccionado, su desglose y la comprobación prevista. Las evidencias de cierre se refieren a los artefactos disponibles, no a una certificación de que cada tarea se ejecutó exactamente en el día indicado.

### Correspondencia con la Wiki
**Fuente principal:** [Sprint 2 en la Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-2). **Referencia de cierre reconstruida:** [`a61cbc3`](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/tree/a61cbc3), correspondiente al estado de `main` al 20/10/2026 según la wiki.

El equipo seleccionó cinco historias y estimó una capacidad de **6 días de trabajo repartidos entre 5 integrantes**. La wiki no detalla asignaciones individuales.

### Objetivo del Sprint
Elegir la pila técnica y definir la estructura de la aplicación. El equipo se propuso implementar registro, inicio de sesión y To-Dos, y avanzar en la gestión de asignaturas y su vista individual.

### Historias seleccionadas
| Historia | Issue | Valor | Estimación orientativa | Entregable previsto | Estado en la revisión |
|---|---|---|---:|---|---|
| HU20 Registro | [#20](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/20) | Alto (transversal) | 2 d | Alta de usuario con contraseña hasheada | Completada |
| HU21 Inicio de sesión | [#22](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/22) | Alto (transversal) | 1 d | Acceso y cierre de sesión | Completada |
| HU27 Lista de To-Dos | [#29](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/29) | Medio | 1 d | CRUD de tareas rápidas por cuenta | Completada |
| HU01 Gestión de asignaturas | [#1](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/1) | — | — | Gestión básica de asignaturas | En progreso |
| HU23 Apartado individual por asignatura | [#24](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/24) | — | — | Vista individual de cada asignatura | En progreso |

Las estimaciones orientativas de HU20, HU21 y HU27 suman 4 días de esfuerzo. No son el total de capacidad estimada del equipo.

### Desglose y secuencia técnica
| Tarea | Actividad | Dependencia | Verificación |
|---|---|---|---|
| S2-01 | Crear la entrada Flask en `app.py` y organizar `templates/` y `static/` | Sprint 1 | La página principal se renderiza |
| S2-02 | Crear tabla `usuarios` y acceso SQLite | S2-01 | Persisten nuevas cuentas |
| S2-03 | Formularios de registro y endpoint `/api/registro` | S2-02 | Valida entradas, rechaza duplicados, hash de contraseña |
| S2-04 | Endpoint `/api/login`, sesión y logout | S2-03 | Credenciales correctas/incorrectas; sesión revocable |
| S2-05 | Tabla de To-Dos y operaciones listar/crear | S2-04 | Los datos pertenecen al usuario |
| S2-06 | Editar, completar y eliminar To-Dos | S2-05 | Se actualiza el estado y persiste |
| S2-07 | Interfaz: formularios, listado, mensajes de error y estados vacíos | S2-03 a S2-06 | Flujo completo en navegador |
| S2-08 | Casos negativos: sesión ausente, IDs ajenos, entradas inválidas | S2-04 a S2-06 | Sin exposición entre cuentas |
| S2-09 | Preparar navegación para asignaturas | S2-01 | Diseño y alcance listos para Sprint 3 |

### Seguimiento de trabajo
| Etapa | Prioridad | Estado de salida |
|---|---|---|
| Arranque | Servidor, esquema, registro y login | Base lista para implementar CRUD |
| Desarrollo | APIs y pantalla de To-Dos | CRUD funcional en ambiente local |
| Integración | Aislamiento por usuario y mensajes | Comprobación integrada |
| Revisión/cierre | HU20, HU21, HU27 y diseño de asignaturas | Incremento utilizable; HU01/HU23 continúan |

### Criterios de aceptación mínimos
1. No registrar emails vacíos o duplicados; la contraseña no se almacena en claro.
2. Autenticación válida crea sesión; credenciales inválidas reciben rechazo.
3. Un usuario ve y manipula solamente sus To-Dos y no los de otro usuario.
4. Las tareas conservan título y estado después de recargar la web.
5. La interfaz comunica errores sin aparentar éxito.

### Dependencias, incidencias y alcance
HU21 requiere HU20 y la tabla usuarios. HU27 necesita autenticación, persistencia y controles de pertenencia. Las funciones de planificador aún no forman parte del objetivo de este incremento. La revisión de seguridad debe acompañar las pruebas; la clave de sesión fija que aparece en versiones posteriores no es válida para un despliegue público.

### Incremento y siguiente Sprint
La revisión de la wiki registra HU20, HU21 y HU27 como completadas. HU01 y HU23 quedaron en progreso, aunque la aplicación ya contaba con una pestaña de asignaturas. **Siguiente paso:** terminar HU01 y HU23, estabilizar navegación por asignaturas y ampliar pruebas de backend y frontend.

**DoD:** endpoint y pantalla integrados, datos persistentes, validaciones y permisos comprobados, documentación actualizada y trabajo revisable.

## Sprint 3 — Sprint Backlog

**Estimación:** días de esfuerzo orientativos (no puntos de historia). **Responsabilidad:** equipo de desarrollo; la asignación individual se registra en la issue correspondiente.<br>


> Las tablas separan el alcance seleccionado, su desglose y la comprobación prevista. Las evidencias de cierre se refieren a los artefactos disponibles, no a una certificación de que cada tarea se ejecutó exactamente en el día indicado.

### Datos y correspondencia con la Wiki
**Periodo:** 20/10/2026–03/11/2026 (dos semanas). **Estado:** Terminado. [Sprint 3 en la Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-3).

La Wiki establece explícitamente tres componentes del Sprint Backlog: **HU01, HU23 y pruebas unitarias**. El objetivo incluye probar y corregir código de sprints anteriores, comentar el código para hacerlo comprensible y mejorar la documentación según el feedback de clase. El plan de ejecución declara la intención de aplicar **Test Driven Development (TDD)** y repartir la responsabilidad de las pruebas entre el equipo. El seguimiento se lleva con GitHub Projects y Daily Scrums presenciales o por chat.

La review refleja que se completaron las dos HU y las pruebas de frontend/backend, pero que el volumen de pruebas limitó el desarrollo de otras funcionalidades. Se priorizaron las pruebas y la calidad sobre incrementar artificialmente el número de HU, dejando los horarios y el planificador para iteraciones futuras.

### Objetivo del Sprint
Pasar de una aplicación de cuentas y To-Dos a un planificador con asignaturas propias y apartados individuales; añadir pruebas de regresión para estabilizar las funcionalidades previas.

### Historias de usuario
| HU | Issue | Valor / estimación | Resultado esperado |
|---|---|---|---|
| HU01 Gestión de asignaturas | [#1](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/1) | Muy alto · 1 d | Alta, edición, borrado y listado por cuenta |
| HU23 Apartado individual | [#24](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/24) | Alto · 1 d | Navegación y detalle separado de la materia |
| Calidad transversal | [tests/](../../tests/) | Esfuerzo técnico | Suites de backend `unittest` y frontend Jest/jsdom |

**Esfuerzo de HU seleccionadas:** 2 días-esfuerzo; pruebas, integración y documentación se planifican como tareas adicionales.

### Tareas del equipo
| ID | Actividad | Dependencia | Evidencia de aceptación |
|---|---|---|---|
| S3-01 | Revisar esquema de asignaturas: id, propietario, nombre | HU20/HU21 | Datos ligados a cuenta |
| S3-02 | Programar endpoints CRUD de asignaturas | S3-01 | Crear, listar, editar y borrar válidos |
| S3-03 | Construir formulario y lista de asignaturas | S3-02 | Acciones disponibles sin recargar innecesariamente |
| S3-04 | Crear la vista individual y navegación | S3-02/S3-03 | Solo muestra la asignatura seleccionada |
| S3-05 | Validar nombres, IDs ausentes y acceso de otra cuenta | S3-02 | Respuestas de error coherentes |
| S3-06 | Escribir tests de backend para auth, To-Dos y asignaturas | S3-01 a S3-05 | `python tests/run_tests.py` |
| S3-07 | Incorporar pruebas de DOM y acciones en JavaScript | S3-03/S3-04 | Jest + jsdom sobre frontend |
| S3-08 | Ejecutar regresión y documentar incidencias | S3-06/S3-07 | Fallos anotados y solución contrastada |
| S3-09 | Completar criterios, documentación y revisión | Todos | Fichas y rutas actualizadas |

### Plan de ejecución
- **Inicio:** revisar el incremento del Sprint 2 y aislar la base de datos de pruebas para no modificar datos reales.
- **Primera integración:** persistencia por cuenta y endpoints de asignaturas.
- **Segunda integración:** apartado individual, navegación y controles de error.
- **Validación:** ejecutar la batería completa y probar independencia entre dos usuarios.
- **Cierre:** entregar HU01 y HU23 junto con las suites de regresión reproducibles.

### Casos de prueba importantes
| Caso | Entrada | Resultado esperado |
|---|---|---|
| Alta correcta | Cuenta autenticada, asignatura válida | Se guarda y aparece en su lista |
| Modificación | ID propio y nuevo nombre | Dato actualizado |
| Borrado | ID propio | Deja de mostrarse |
| Permiso | ID de asignatura ajena | No acceder ni modificar |
| ID inexistente | Consulta/edición/borrado | Error controlado |
| Regresión | Login y To-Dos del Sprint 2 | Siguen funcionando |

### Riesgos y controles
Riesgo de regresión al ampliar la API (ejecutar toda la batería), riesgo de acceso cruzado a datos (validar propietario en servidor), riesgo de pruebas que modifiquen `todos.db` (usar base temporal), y de interfaces inconsistentes (revisión conjunta de formularios).

### Review, DoD y continuidad
**Incremento:** gestión y detalle de asignaturas, con tests básicos de backend y frontend, tal como documenta el [README](../../README.md). Criterios DoD: integración en `main`, aislamiento de usuario, errores controlados y pruebas con resultados consultables.

**Próximo sprint:** usar asignaturas como referencia de tareas académicas, horario y temario; conectar objetivos de dificultad y prioridad y añadir recordatorios.

## Sprint 4 — Sprint Backlog


**Estimación:** días de esfuerzo orientativos (no puntos de historia). **Responsabilidad:** equipo de desarrollo; la asignación individual se registra en la issue correspondiente.<br>


> Las tablas separan el alcance seleccionado, su desglose y la comprobación prevista. Las evidencias de cierre se refieren a los artefactos disponibles, no a una certificación de que cada tarea se ejecutó exactamente en el día indicado.

### Datos y correspondencia con la Wiki
**Periodo:** 03/11/2026–17/11/2026 (dos semanas). **Estado:** Finalizado. [Sprint 4 en la Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-4).

La selección oficial de **seis HU** en la Wiki fue HU04, HU05, HU07, HU12, HU19 y HU26. La planificación dividió el trabajo en dos bloques: **gestión por asignatura** (HU04, HU12, HU19, HU26) y **planificación horaria** (HU05, HU07). El objetivo era desarrollar formularios y persistencia Flask/SQLite, frontend HTML/CSS/JS y pruebas.

La continuidad de **HU07 hacia Sprint 5** es expresa en la Wiki de Sprint 5: se encontraba pendiente del sprint anterior. Por ello, su presencia en este backlog es un **compromiso inicial del Sprint 4**, no prueba de entrega terminada en su cierre. La capacidad no se recalcula como si HU07 se hubiese completado dos veces.

### Objetivo del Sprint
Convertir las asignaturas en una agenda académica utilizable: registrar tareas, entregas y exámenes, guardar horario de clases y temario, y visualizar recordatorios y calendario semanal.

### Historias seleccionadas y estimación
| HU | Issue | Estimación | Alcance del incremento |
|---|---|---:|---|
| HU04 Actividades y exámenes | [#4](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/4) | 2 d | CRUD, fechas y vinculación opcional/obligatoria según tipo |
| HU05 Horario de clases | [#5](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/5) | 1 d | Franjas recurrentes y días no lectivos |
| HU12 Dificultad/prioridad | [#12](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/12) | 1 d | Parámetros por asignatura |
| HU19 Recordatorios | [#19](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/19) | 2 d | Próximos eventos y avisos |
| HU26 Temario | [#27](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/27) | 1 d | Gestión de temas dentro de materias |
| HU07 Calendario semanal | [#7](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/7) | 2 d | Vista de siete días; conectada con el motor HU06 |

**Suma orientativa de estimaciones:** 9 días-esfuerzo, con paralelización y dependencias. HU03 se consolida en HU04; HU09 en HU07; no contar esas fichas dos veces.

### Desglose operativo
| Tarea | Trabajo | Bloqueos/dependencias | Prueba de aceptación |
|---|---|---|---|
| S4-01 | Diseñar tablas y migraciones de actividades y horarios | HU01 y SQLite | Datos existentes conservados |
| S4-02 | Formularios/API de tareas, entregas y exámenes | S4-01 | Crear, editar, borrar y consultar |
| S4-03 | Validar fechas: hoy/futuro, rechazar ayer al crear | S4-02 | Caso límite y regresión [#48](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/48) |
| S4-04 | Vincular exámenes a asignaturas propias | S4-02 | No admite asignatura de otra cuenta |
| S4-05 | Cuadrícula del horario y validación de solapes | S4-01 | Franjas coherentes y editables |
| S4-06 | Festivos y períodos no lectivos | S4-05 | Se excluyen según el modelo de horarios |
| S4-07 | Configurar dificultad y prioridad de materias | HU01 | Valores persistentes por asignatura |
| S4-08 | CRUD de temario por asignatura | HU01/HU23 | Temas por usuario y materia |
| S4-09 | Panel de recordatorios y antelación | S4-02 | Avisos basados en próximas fechas |
| S4-10 | Vista calendario semanal de siete días | HU06, HU05 | Sesiones horarias ordenadas |
| S4-11 | Tests de API, fechas, permisos y frontend | Todas | Regresión sin romper Sprints 2–3 |
| S4-12 | Revisión de documentación y entrega | Todas | Historias, README y evidencias coherentes |

### Seguimiento y decisiones de alcance
- **To Do:** esquema, validaciones de fecha y reglas de relación con asignaturas.
- **In Progress:** desarrollo de actividades y horarios; prioridad y temario pueden trabajarse en paralelo una vez HU01 está estable.
- **In Review:** probar fechas límite, solapamientos, aislamiento de usuarios y errores de formularios.
- **Completed:** únicamente elementos que cumplan criterios y se hayan incorporado al incremento.

El calendario **HU07** depende del motor HU06: se visualiza una **vista previa**, no un historial individual de sesiones guardadas en SQLite. El motor y HU13 no deben contarse como parte duplicada de este sprint si se completaron fuera de su selección.

### Riesgos y defectos relevantes
| Riesgo | Severidad | Respuesta |
|---|---|---|
| Introducir fechas pasadas | Alta | Test de ayer/hoy/mañana y validación backend |
| Solapar clases | Media | Comprobar intervalos y rechazar conflictos |
| Acceder a datos ajenos | Alta | Filtrar por `usuario_id` en servidor |
| Duplicar minutos del examen | Media | Examinar solo urgencia; objetivo de su asignatura |
| Vinculaciones huérfanas al borrar asignaturas | Alta | Revisar regla de integridad; riesgo registrado en RTF |

### Review y resultados
El [README](../../README.md) documenta como finalizadas HU04, HU05, HU12, HU19 y HU26; HU07 queda pendiente y se arrastra expresamente al Sprint 5 según la Wiki. Se conserva esa distinción: **no se atribuye automáticamente HU07 a la versión exacta de cierre**. Las revisiones del Grupo 4 y 5 identificaron discrepancias en documentación, pruebas y reglas de borrado que precisan seguimiento.

**DoD:** validación en servidor, funcionamiento de la pantalla, pruebas de datos ajenos y límites, código en main y documentación actualizada. **Transición a Sprint 5:** revisar trazabilidad y calidad, completar núcleo de planificación y priorizar deuda técnica.

## Sprint 5 — Sprint Backlog


**Periodo:** 17/11/2026–01/12/2026 · **Duración:** 2 semanas · **Estado:** Terminado<br>

### Sprint Goal
Continuar con las HU de la aplicación, priorizando la **generación del plan semanal de estudio**, posible después de haber implementado funciones de asignaturas, horarios y actividades. Añadir personalización, accesibilidad visual y juegos breves, junto con pruebas y correcciones de funcionalidades anteriores.

### Sprint Backlog acordado
| Orden de trabajo | HU | Issue | Estimación de ficha | Entregable / aceptación |
|---|---|---|---:|---|
| 1 | HU13 — Horas deseadas por asignatura | [#13](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/13) | 1 d | Guardar objetivo semanal en minutos por asignatura |
| 2 | HU06 — Generación automática del plan | [#6](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/6) | 3 d | Repartir sesiones y respetar restricciones y prioridades |
| 3 | HU07 — Calendario semanal (pendiente de Sprint 4) | [#7](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/7) | 2 d | Mostrar sesiones ordenadas por día/hora |
| 4 | HU16 — Perfil y preferencias de aprendizaje | [#16](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/16) | 2 d | Configuración personal por usuario |
| 5 | HU40 — Modo claro/oscuro | [#50](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/50) | 1 d | Elegir y conservar tema visual |
| 6 | HU41 — Aprovechar ancho del panel | [#51](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/51) | 0,5 d | Distribución adaptable de panel |
| 7 | HU44 — Ajedrez diario | [#54](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/54) | 2 d | Retos diarios y salida controlada si falla el proveedor |
| 8 | HU45 — Sudoku diario | [#56](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/56) | 1,5 d | Tablero diario y comprobación |
| 9 | HU46 — Juego 2048 | [#57](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/57) | 1 d | Partida interactiva durante descansos |
| 10 | HU47 — Simon | [#58](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/58) | 1 d | Secuencia de memoria comprobable |

**Total estimativo de fichas:** 15 días-esfuerzo, sujeto a integración, revisión y pruebas; no representa 15 días de calendario ni horas registradas. HU07 llega pendiente de Sprint 4 y no se suma como historia completada allí.

### Desglose de tareas técnicas
| ID | Tarea | Relación | Verificación |
|---|---|---|---|
| S5-01 | Añadir objetivos de minutos semanales por materia y validarlos | HU13, HU01 | Altas y ediciones persistentes en SQLite |
| S5-02 | Obtener restricciones de horarios, descansos y actividades | HU06, HU05, HU11, HU04 | Entradas coherentes para el generador |
| S5-03 | Implementar algoritmo de reparto, urgencia y déficit | HU06, HU12, HU13 | Pruebas de límites, incompatibilidades y suma de minutos |
| S5-04 | Crear vista semanal de siete días en Inicio/Plan | HU07, HU06 | Horas y asignaturas visibles sin solaparse |
| S5-05 | Conservar parámetros y vista previa del plan en navegador | HU06/HU07 | `localStorage` por cuenta en ese navegador |
| S5-06 | Perfil, preferencias y personalización visual | HU16 | Carga y modificación de preferencias |
| S5-07 | Selector claro/oscuro y diseño adaptable | HU40/HU41 | Persistencia de preferencia y responsive |
| S5-08 | Integrar puzzles diarios de ajedrez y fallback | HU44 | Cinco problemas o reserva local |
| S5-09 | Implementar Sudoku con tablero diario y validación | HU45 | Entrada correcta/incorrecta controlada |
| S5-10 | Implementar mecánica 2048 y controles | HU46 | Combinaciones, puntuación, fin de juego |
| S5-11 | Implementar secuencias Simon y progreso | HU47 | Repetición y error detectados |
| S5-12 | Ejecutar pruebas de regresión; corregir integración | Todas | Tests backend y frontend reproducibles |
| S5-13 | Revisar HU, documentación, dependencias y observaciones RTF | Todas | Estados y evidencias trazables |

### Plan de ejecución
1. Preparar HU13 y compatibilidad de datos para alimentar HU06.
2. Integrar restricciones del horario y actividades para generar planes válidos.
3. Completar HU07, arrastrada del Sprint 4, sin contarla dos veces.
4. Paralelizar personalización y minijuegos en bloques diferenciados, con pruebas.
5. Hacer integración y regresión, documentar cambios y comprobar las HU comprometidas.

#### Seguimiento Scrum
| Fase | Contenido | Control |
|---|---|---|
| To Do | Selección de 10 historias y desglose | Prioridad y dependencias visibles |
| In Progress | HU13/HU06/HU07 primero; otros bloques en paralelo | Commits frecuentes, avances compartidos |
| In Review | Tests, interfaz y consistencia entre módulos | Revisión de resultados y errores |
| Completed | Historias cuya aceptación se haya contrastado | Código y documentación enlazados |

La planificación de la Wiki señala mayor número de historias gracias a la experiencia adquirida y un esfuerzo por aplicar **TDD** y realizar commits más frecuentes (*commit intensive*). No se atribuye aquí a una persona concreta una tarea sin un registro de responsabilidad.

### Sprint Review y alcance alcanzado
Según la Wiki, el sprint logró implementar el núcleo de generación y visualización del plan semanal y varias historias de personalización y juegos, con pruebas y ajustes a funcionalidades anteriores. También se trabajó en documentación y resolución de problemas de HU y RTF.

- HU06/HU07: bloqueo visual de horarios, reparto según objetivos y circunstancias, déficit horario y vista semanal.
- HU02: disponibilidad recurrente por día pendiente. Los bloqueos disponibles son por fecha.
- HU12/HU13: objetivos semanales, dificultad y prioridad integrados en el reparto.
- HU16: preferencias de aprendizaje y personalización de perfil/avatar.
- HU40/HU41: tema visual y aprovechamiento del espacio.
- HU44–HU47: minijuegos incluidos en el alcance del sprint.

**Limitaciones a registrar:** el plan permanece como vista previa en `localStorage`; no se gestionan sesiones individuales persistentes en SQLite (HU10/HU14/HU15). La API externa de ajedrez puede fallar; existe fallback. El [índice del backlog](../scrum/Indice-backlog.md), cuya foto es del 25/11, precede al cierre de Sprint 5 y contiene estados que deben revisarse frente a las fichas/Issues actuales.

### Riesgos y control de calidad
| Riesgo | Medida |
|---|---|
| Objetivos superiores al tiempo disponible | Mostrar déficit, no inventar sesiones |
| Solapamientos horarios | Probar clases, bloqueos y descansos |
| Dependencia de API externa | Fallback o aviso controlado |
| Muchas HU para dos semanas | Integración temprana, prioridad del motor y commits pequeños |
| Estados de HU contradictorios | Contrastar issues, fichas y pruebas |
| RTF con defectos pendientes | Registrar hallazgo, cambio y evidencia sin cerrar por anticipado |

### Definición de terminado y cierre
La verificación debe incluir criterios de aceptación, pruebas reproducibles, integración y documentación. La página de la Wiki declara **Sprint 5 terminado**; ese estado del sprint no equivale por sí solo a cerrar todas las incidencias o a afirmar que HU10/HU14/HU15 estén implementadas.

**Próximos pasos:** normalizar estados de Issues, corregir hallazgos de RTF y priorizar persistencia de sesiones, disponibilidad recurrente detallada y accesibilidad.

## Sprint Final · seguimiento del cierre

El [balance del Sprint Final](Cierre-del-Sprint-Final.md) recoge en una página el plan, los resultados y el aprendizaje. Esta tabla muestra el estado descrito en la memoria; no sustituye al acta de review ni confirma la publicación de la release.

| Trabajo | Estado documentado | Evidencia |
| --- | --- | --- |
| Cerrar HU27 y HU41 | Terminadas el 14 de diciembre: búsqueda combinada con estado y métricas de Inicio en dos columnas a 768 px. | [Product Backlog](Memoria%20Final.md#26-product-backlog) · [Código y pruebas](04-Codigo-y-pruebas.md) |
| Completar memoria y evidencias de las RTF | Informes incorporados y seguimiento de correcciones actualizado. Hay verificaciones y actas definitivas por confirmar; no se dan por hechas. | [Índice de RTF](../rtf/README.md) · [Seguimiento](../rtf/Seguimiento.md) |
| Facilitar la evaluación local | Instrucciones de instalación y primer uso en la memoria. El equipo aplazó el alojamiento público. | [Cómo ejecutar StudyPlan](Memoria%20Final.md#cómo-ejecutar-studyplan-en-local) |
| Verificar y publicar la release | Registrar pruebas de la versión etiquetada y hacer la entrega en GitHub antes del 18 de diciembre. | [Verificación de la release](Verificacion-de-la-release.md) |
