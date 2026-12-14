# Sprint 2 — Sprint Backlog

[Memoria Final, apartado 2.7](../entrega-final/Memoria%20Final.md#27-sprint-backlog). Este documento conserva el compromiso y resultado históricos del sprint, no el estado actual de sus issues.

**Fuentes:** [catálogo vigente](../entrega-final/Historias-de-usuario.md) · [índice del Product Backlog](../scrum/Indice-backlog.md) · [Sprint 2 en la wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-2). Para las columnas y estados actuales del tablero consulta el [extracto público](../entrega-final/Extracto-del-tablero.md).


**Periodo:** 02/10/2026–20/10/2026 · **Estado:** Finalizado  
**Estimación:** días de esfuerzo orientativos (no puntos de historia). **Responsabilidad:** equipo de desarrollo; la asignación individual se registra en la issue correspondiente.  


> Las tablas separan el alcance seleccionado, su desglose y la comprobación prevista. Las evidencias de cierre se refieren a los artefactos disponibles, no a una certificación de que cada tarea se ejecutó exactamente en el día indicado.

## Correspondencia con la Wiki
**Fuente principal:** [Sprint 2 en la Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-2). **Referencia de cierre reconstruida:** [`a61cbc3`](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/tree/a61cbc3), correspondiente al estado de `main` al 20/10/2026 según la wiki.

El equipo seleccionó cinco historias y estimó una capacidad de **6 días de trabajo repartidos entre 5 integrantes**. La wiki no detalla asignaciones individuales.

## Objetivo del Sprint
Elegir la pila técnica y definir la estructura de la aplicación. El equipo se propuso implementar registro, inicio de sesión y To-Dos, y avanzar en la gestión de asignaturas y su vista individual.

## Historias seleccionadas
| Historia | Issue | Valor | Estimación orientativa | Entregable previsto | Estado en la revisión |
|---|---|---|---:|---|---|
| HU20 Registro | [#20](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/20) | Alto (transversal) | 2 d | Alta de usuario con contraseña hasheada | Completada |
| HU21 Inicio de sesión | [#22](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/22) | Alto (transversal) | 1 d | Acceso y cierre de sesión | Completada |
| HU27 Lista de To-Dos | [#29](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/29) | Medio | 1 d | CRUD de tareas rápidas por cuenta | Completada |
| HU01 Gestión de asignaturas | [#1](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/1) | — | — | Gestión básica de asignaturas | En progreso |
| HU23 Apartado individual por asignatura | [#24](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/24) | — | — | Vista individual de cada asignatura | En progreso |

Las estimaciones orientativas de HU20, HU21 y HU27 suman 4 días de esfuerzo. No son el total de capacidad estimada del equipo.

## Desglose y secuencia técnica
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

## Seguimiento de trabajo
| Etapa | Prioridad | Estado de salida |
|---|---|---|
| Arranque | Servidor, esquema, registro y login | Base lista para implementar CRUD |
| Desarrollo | APIs y pantalla de To-Dos | CRUD funcional en ambiente local |
| Integración | Aislamiento por usuario y mensajes | Comprobación integrada |
| Revisión/cierre | HU20, HU21, HU27 y diseño de asignaturas | Incremento utilizable; HU01/HU23 continúan |

## Criterios de aceptación mínimos
1. No registrar emails vacíos o duplicados; la contraseña no se almacena en claro.
2. Autenticación válida crea sesión; credenciales inválidas reciben rechazo.
3. Un usuario ve y manipula solamente sus To-Dos y no los de otro usuario.
4. Las tareas conservan título y estado después de recargar la web.
5. La interfaz comunica errores sin aparentar éxito.

## Dependencias, incidencias y alcance
HU21 requiere HU20 y la tabla usuarios. HU27 necesita autenticación, persistencia y controles de pertenencia. Las funciones de planificador aún no forman parte del objetivo de este incremento. La revisión de seguridad debe acompañar las pruebas; la clave de sesión fija que aparece en versiones posteriores no es válida para un despliegue público.

## Incremento y siguiente Sprint
La revisión de la wiki registra HU20, HU21 y HU27 como completadas. HU01 y HU23 quedaron en progreso, aunque la aplicación ya contaba con una pestaña de asignaturas. **Siguiente paso:** terminar HU01 y HU23, estabilizar navegación por asignaturas y ampliar pruebas de backend y frontend.

**DoD:** endpoint y pantalla integrados, datos persistentes, validaciones y permisos comprobados, documentación actualizada y trabajo revisable.
