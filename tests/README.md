# Pruebas del proyecto (IS1)

El proyecto tiene pruebas del backend Python/Flask y pruebas del frontend JavaScript.
Las pruebas frontend usan un DOM simulado y respuestas HTTP falsas: no requieren
un servidor Flask ni modifican `todos.db`.

El [apartado de pruebas de la Memoria Final](../docs/entrega-final/Memoria%20Final.md#5-código) describe cómo se eligieron y usaron los casos. Para repetir el arranque en local no hace falta Node.js; para repetir Jest se necesita Node.js 20 o posterior. Antes de entregar, guardar la ejecución de la etiqueta en la [verificación de la release](../docs/entrega-final/Verificacion-de-la-release.md).

## Resultados registrados

Esta es la tabla de referencia de los recuentos de pruebas (RTF G4 L-03 y G5 20). Si otro documento da una cifra distinta, manda esta. Las cifras de los informes RTF se refieren a la versión que revisó cada grupo y se conservan allí como históricas.

| Fecha | Commit | Comando | Casos | Aprobados | Fallidos |
|---|---|---|---:|---:|---:|
| 23/11/2026 | — | `npm.cmd run test:all` (Jest) | 156 | 156 | 0 |
| 23/11/2026 | — | `npm.cmd run test:all` (Python) | 178 | 178 | 0 |
| 05/12/2026 | — | `python tests/run_tests.py` (dos veces y con Coverage) | 216 | 216 | 0 |
| 08/12/2026 | `26baf82` | `python tests/run_tests.py` | 216 | 216 | 0 |
| 08/12/2026 | `26baf82` | `npm.cmd run test:frontend` (10 suites) | 166 | 166 | 0 |
| 08/12/2026 | `de23032` | `python tests/run_tests.py` | 217 | 217 | 0 |
| 08/12/2026 | `de23032` | `npm.cmd run test:frontend` (10 suites) | 166 | 166 | 0 |
| 14/12/2026 | `c1aaf63` | `python tests/run_tests.py` | 218 | 217 | 1 |
| 14/12/2026 | `d135b94` | `python tests/run_tests.py` | 218 | 218 | 0 |
| 14/12/2026 | `d135b94` | `npm.cmd run test:frontend` (10 suites) | 168 | 168 | 0 |
| 14/12/2026 | HU27 y HU41 sobre `f8ca3d1` | `npm run test:all` (Python) | 219 | 219 | 0 |
| 14/12/2026 | HU27 y HU41 sobre `f8ca3d1` | `npm run test:all` (Jest, 10 suites) | 171 | 171 | 0 |

La prueba 217 es `test_recordatorios_indican_la_asignatura_si_existe`, añadida en `eb3ecc7` (HU19 CA02).

El fallo de `c1aaf63` fue de la prueba `test_dashboard_contiene_las_cuadriculas_esperadas`: buscaba en Inicio el catálogo de módulos, que se acababa de retirar. Se actualizó en `d135b94`.

## Ejecutar las pruebas del backend

Desde la raíz del repositorio:

```bash
pip install -r requirements-dev.txt
python tests/run_tests.py
```

La suite usa `unittest`, el cliente de pruebas de Flask y SQLite temporal. El ejecutor
crea una carpeta temporal para la ejecución y establece `PLANIFICADOR_DATABASE` antes
de descubrir o importar las pruebas. Comprueba que la aplicación usa ese archivo; cada
caso con estado persistente crea además su propia base temporal. Las conexiones se
cierran antes de limpiar sus carpetas. Por eso las pruebas no crean ni migran el
`todos.db` de desarrollo.

La ruta de la base se puede configurar también para una ejecución local mediante la
variable de entorno `PLANIFICADOR_DATABASE`; sin ella, la aplicación conserva
`todos.db` junto a `app.py`. Ejecuta las pruebas con `python tests/run_tests.py` o
`npm run test:all`, no importando `app.py` directamente en una sesión de pruebas.

### Plan y casos de prueba

- **Nivel y requisito:** pruebas de integración de la API Flask con SQLite para
  autenticación, permisos, aislamiento de datos, planificación y migraciones.
- **Técnica y datos:** `unittest` y el cliente Flask; cada caso crea datos explícitos
  en una base temporal, sin depender de datos de desarrollo.
- **Casos de referencia:** `test_initialize_database_migra_columnas_ausentes`
  construye un esquema antiguo, verifica que se conserven usuario, To-Do y asignatura
  tras dos inicializaciones; `test_hu04_fechas_ayer_hoy_y_manana_en_alta_y_edicion`
  comprueba límites de fechas; `test_permite_clases_adyacentes_o_en_dias_distintos`
  cubre clases contiguas; y `test_proteccion_rutas_sin_autenticacion` verifica el
  rechazo de peticiones sin permisos.
- **Resultado esperado:** todas las pruebas finalizan con `OK`; el esquema antiguo
  conserva sus datos y recibe las columnas nuevas, y la base de desarrollo permanece
  intacta.

Para medir cobertura de los módulos principales, con `coverage` instalado desde
`requirements-dev.txt`:

```bash
python -m coverage run -m tests.run_tests
python -m coverage report -m app.py planificador.py
```

**Verificación de aislamiento (2026-12-05):** `python tests/run_tests.py` pasó dos veces,
con 216 pruebas en cada ejecución. La ejecución bajo Coverage también pasó las 216
pruebas; el informe dio 96 % para `app.py` y 97 % para `planificador.py` (97 % conjunto).
El SHA-256 de `todos.db` fue idéntico antes y después de las tres ejecuciones.

## Ejecutar las pruebas del frontend

Las pruebas del frontend usan **Jest** como ejecutor, junto con `jsdom` para simular
el navegador. Necesitas [Node.js 20 o posterior](https://nodejs.org/) y npm.
Abre el terminal integrado de VS Code en la raíz del repositorio y ejecuta:

```bash
npm.cmd install --no-package-lock
npm.cmd run test:frontend
```

El primer comando instala las dependencias de desarrollo declaradas en `package.json`
(Jest y jsdom). El segundo ejecuta diez archivos: `app.test.js`, `theme.test.js`,
`plan.test.js`, `objetivos.test.js`, `examenes-form.test.js`,
`editar-asignaturas.test.js`, `avatar-flags.test.js`, `daily-chess.test.js`,
`mini-games.test.js` y `preferencias-estudio.test.js`.
Comprueban lógica JavaScript con un DOM y respuestas simuladas: no inician Flask ni
contactan con proveedores externos. La opción de Node `--experimental-vm-modules` activa el soporte ESM que
Jest necesita para los imports del proyecto; por eso puede aparecer una advertencia de
Node sobre módulos VM experimentales.

Comandos útiles, siempre desde la raíz del repositorio:

```powershell
# Ejecutar solo las pruebas del frontend
npm.cmd run test:frontend

# Alias abreviado para las pruebas del frontend
npm.cmd test

# Ejecutar solo los casos cuyo nombre contenga el texto indicado
npm.cmd run test:frontend -- --testNamePattern="asignatura"

# Ejecutar las pruebas JavaScript y después las del backend Python
npm.cmd run test:all
```

Jest informa cuántas pruebas pasaron o fallaron y termina con un código de error distinto
de cero si alguna falla. Para repetir la ejecución tras cambiar el código, vuelve a lanzar
`npm.cmd run test:frontend`. El filtro `--testNamePattern` es útil para iterar sobre una
prueba concreta; si no coincide con ningún nombre, Jest no ejecutará casos.

En VS Code se pueden ejecutar estos comandos desde el terminal integrado de PowerShell.
Las pruebas Python continúan disponibles mediante `unittest`; las JavaScript se ejecutan
con Jest.

## Cobertura provisional

- Backend: registro y sesiones; To-Dos; asignaturas y temas; tareas, entregas y exámenes; horarios y períodos libres; generación de planes, objetivos semanales y bloqueos; recordatorios; escudos y endpoints de ajedrez, incluido el fallback local.
- Frontend: navegación y feedback; operaciones de tareas y asignaturas; temas; plan semanal, descansos y bloqueos; formulario de tareas/entregas con carga y asociación de asignatura; formularios de objetivos y exámenes; tema visual; banderas y ajedrez.
- Para el listado exacto de módulos, consulta los patrones `tests/test_*.py` y `tests/*.test.js`, y los scripts de `package.json`.
- El reparto de horas extra comprueba que las tareas/entregas sin objetivo semanal no queden sin tiempo por las asignaturas, que la actividad con plazo más cercano gane prioridad cuando hay carga comparable y que se respeten los objetivos semanales explícitos.

## Pruebas de asignaturas

Las pruebas de asignaturas verifican el contrato de la API implementada en `app.py`. Comprueban creación, listado, detalle, edición, borrado, validación de entradas, autenticación y aislamiento por usuario.

El contrato usado por las pruebas es:

- `GET /api/asignaturas`: lista del usuario autenticado.
- `POST /api/asignaturas` con `{"nombre": "..."}`: creación (`201`).
- `GET /api/asignaturas/<id>`: detalle individual.
- `PATCH /api/asignaturas/<id>` con `{"nombre": "..."}`: edición.
- `DELETE /api/asignaturas/<id>`: borrado.
- El nombre se recorta y no puede faltar, quedar vacío ni ser de tipo distinto a texto.
- Las rutas requieren sesión; asignaturas inexistentes o pertenecientes a otra cuenta responden `404`.
- Las respuestas de detalle/creación incluyen `id`, `usuario_id` y `nombre`. El apartado individual devuelve solo la asignatura solicitada.

Las pruebas de asignaturas verifican la identidad y separación de esas entidades. Los temas y las actividades tienen pruebas y contratos propios; esta sección no sustituye esas pruebas ni comprueba la navegación visual en un navegador real.

## Alcance

**Estado:** las pruebas de Python ejercitan el backend con su cliente de pruebas; Jest ejercita diez suites frontend con un DOM simulado. No son pruebas visuales en un navegador real ni validan en vivo las APIs externas de ajedrez y escudos.

## Metodología

La estructura de una suite no demuestra por sí sola que se haya seguido TDD; para afirmarlo habría que verificar el historial del ciclo prueba fallida, implementación y refactorización. En esta corrección, las regresiones del reparto y de edición sin asignatura fallaron antes del cambio y pasaron después. El 23 de noviembre de 2026, `npm.cmd run test:all` terminó con 156 pruebas Jest y 178 pruebas Python superadas. Python emitió una advertencia no fatal de conexión SQLite abierta; la ejecución terminó con `OK`. La prueba frontend titulada «fallo de la API se muestra al usuario» todavía no contiene aserciones y no debe contarse como verificación efectiva de ese comportamiento.
