# Sprint 1 — Sprint Backlog

[Memoria Final, apartado 2.7](../entrega-final/Memoria%20Final.md#27-sprint-backlog). Este documento conserva el compromiso y resultado históricos del sprint, no el estado actual de sus issues.

**Fuentes:** [catálogo vigente](../entrega-final/Historias-de-usuario.md) · [índice del Product Backlog](../scrum/Indice-backlog.md) · [Sprint 1 en la wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-1). Para las columnas y estados actuales del tablero consulta el [extracto público](../entrega-final/Extracto-del-tablero.md).

**Proyecto:** Planificador de Estudios · IS1, UCM · **Equipo:** Grupo 6  
**Repositorio:** [main](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios) · **Tablero:** To Do → In Progress → In Review → Completed  
**Estimación:** días de esfuerzo orientativos (no puntos de historia). **Responsabilidad:** equipo de desarrollo; la asignación individual se registra en la issue correspondiente.  


> Las tablas separan el alcance seleccionado, su desglose y la comprobación prevista. Las evidencias de cierre se refieren a los artefactos disponibles, no a una certificación de que cada tarea se ejecutó exactamente en el día indicado.

## Datos y correspondencia con la Wiki
**Periodo:** 18/09/2026–02/10/2026 (dos semanas). **Denominación de la Wiki:** «Diseño y Definición del Backlog. Historias de usuario». [Sprint 1 en la Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-1).

La página de este sprint indica expresamente que **no hubo Sprint Backlog funcional**, porque la finalidad era elaborar las historias de usuario que se seleccionarían en los sprints siguientes. Por tanto, las tareas S1-01 a S1-07 de este documento forman un **desglose de gestión del propio sprint**, no historias funcionales comprometidas entonces ni una lista original de la Wiki. Se respetan los objetivos de esa página: redactar HU e Issues, configurar GitHub Projects y comenzar README, licencia y documentación.

La review registra que se completaron la planificación inicial y el tablero. La retrospectiva comenta que la comunicación mediante conversaciones breves y chat funcionó, pero el trabajo se concentró excesivamente en la segunda mitad de las dos semanas. **Mejora para el Sprint 2:** repartir antes las tareas y hacer seguimiento más frecuente.

## Objetivo del Sprint
Dejar preparado un producto realizable y un flujo de trabajo compartido: alcance inicial del planificador, historias de usuario verificables, tecnologías, repositorio y tablero para comenzar la construcción del MVP.

## Selección y alcance
Desglose operativo del trabajo del primer sprint, no un Sprint Backlog funcional formal. Las historias funcionales aún no se consideran entregadas solo por estar especificadas; HU20, HU21 y HU27 se preparan para implementarse en el Sprint 2. Criterio de éxito: backlog inicial priorizado, equipo alineado en la tecnología y proyecto organizado en GitHub.

## Trabajo comprometido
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

## Dependencias y orden
1. Definir visión y alcance antes de cerrar las HU.
2. Priorizar historias antes de seleccionar incrementos funcionales.
3. Decidir arquitectura antes de implementar endpoints.
4. Tener tablero e Issues operativos para seguir los cambios en el siguiente sprint.

## Seguimiento
| Momento | Columna y actividad | Evidencia esperada |
|---|---|---|
| Inicio | To Do: alcance, backlog, tecnología, repositorio | README inicial, issues |
| Durante | In Progress: refinamiento, validación INVEST y prototipos | Actualizaciones documentadas |
| Revisión | In Review: detectar ambigüedades, duplicados y estimaciones incoherentes | Fichas contrastadas |
| Cierre | Completed para artefactos aprobados; lo funcional pasa al Sprint 2 | Selección de HU20/HU21/HU27 |

## Definición de terminado aplicada
- Historias identificables, entendibles y con criterios de aceptación comprobables.
- Valor y estimación presentes en las fichas; dependencias críticas visibles.
- Repositorio y tablero accesibles; decisiones técnicas coherentes con el producto.
- Elementos no implementados siguen en Product Backlog: no marcar como funcional una maqueta.

## Riesgos y tratamiento
| Riesgo | Efecto | Respuesta |
|---|---|---|
| Backlog demasiado grande | Pérdida de foco | Escoger MVP pequeño y ordenar por valor |
| Solapamiento de HU | Doble trabajo | Revisar INVEST y relaciones |
| Cambio de stack | Retrabajo | Fijar stack mínimo y justificarlo |
| Plan sin pruebas | Defectos tardíos | Adoptar DoD desde el inicio |

## Revisión del incremento y transición
**Resultado de etapa:** base del proyecto y backlog inicial definidos; el siguiente incremento se centra en cuentas y To-Dos. **No se contabiliza ninguna HU de negocio como implementada en este sprint.**

**Acciones para Sprint 2:** iniciar estructura Flask, tablas de usuarios y To-Dos, formularios de registro/login y CRUD de notas rápidas. Consultar [README](../../README.md) y [HU20](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/20), [HU21](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/22), [HU27](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/issues/29).
