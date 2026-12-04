# Sprint 2 — Sprint Backlog
**Proyecto:** Planificador de Estudios · IS1, UCM · **Equipo:** Grupo 6  
**Repositorio:** [main](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios) · **Tablero:** To Do → In Progress → In Review → Completed  
**Estimación:** días de esfuerzo orientativos (no puntos de historia). **Responsabilidad:** equipo de desarrollo; la asignación individual se registra en la issue correspondiente.  
**Fuentes de control:** [Historias de usuario](../Historias-de-usuario.md), [índice de backlog](../Indice-backlog.md), [README](../../README.md) y [GitHub Issues](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues).  

> Las tablas separan el alcance seleccionado, su desglose y la comprobación prevista. Las evidencias de cierre se refieren a los artefactos disponibles, no a una certificación de que cada tarea se ejecutó exactamente en el día indicado.

## Correspondencia con la Wiki
**Fuente:** [Sprint 2 en la Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-2) y [índice de asignación de HU](../Indice-backlog.md). El Sprint 2 precede al periodo del Sprint 3, que comienza el 20/10/2026.

El reparto de HU asentado en el índice es **HU20 (registro), HU21 (login) y HU27 (To-Dos)**, con trabajo inicial de HU01/HU23 continuado en Sprint 3. No se asigna una fecha exacta de inicio/cierre ni responsables nominales si no constan contrastados. Esos datos no se deben deducir de la secuencia de commits.

## Objetivo del Sprint
Obtener un primer incremento ejecutable: un usuario puede registrarse, iniciar sesión y gestionar su propia lista rápida de tareas desde la web, con persistencia en SQLite.

## Historias seleccionadas
| Historia | Issue | Valor | Estimación original | Entregable |
|---|---|---|---:|---|
| HU20 Registro | [#20](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/20) | Alto (transversal) | 2 d | Alta de usuario con contraseña hasheada |
| HU21 Inicio de sesión | [#22](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/22) | Alto (transversal) | 1 d | Acceso y cierre de sesión |
| HU27 Lista de To-Dos | [#29](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/29) | Medio | 1 d | CRUD de tareas rápidas por cuenta |
| HU01/HU23 | [#1](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/1) / [#24](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/24) | Alto/muy alto | Evolutivo | Diseño inicial de asignaturas y sus vistas; completado funcional en Sprint 3 |

**Esfuerzo funcional base:** 4 días-esfuerzo para HU20, HU21 y HU27, sin duplicar la parte de HU01/HU23 que continuará.

## Desglose y secuencia técnica
| Tarea | Actividad | Dependencia | Verificación |
|---|---|---|---|
| S2-01 | Crear entrada Flask y organización `templates/`, `static/`, `backend/` | Sprint 1 | La página principal se renderiza |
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
El [README](../../README.md) recoge HU20, HU21 y HU27 como funcionalidades del Sprint 2 y presenta el dashboard inicial. **Siguiente paso:** terminar HU01 y HU23, estabilizar navegación por asignaturas y ampliar pruebas de backend y frontend.

**DoD:** endpoint y pantalla integrados, datos persistentes, validaciones y permisos comprobados, documentación actualizada y trabajo revisable.
