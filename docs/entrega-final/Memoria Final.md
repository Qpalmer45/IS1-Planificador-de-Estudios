# Memoria final

## 1. Introducción

## 2. Scrum

### 2.1. Estructura y funcionamiento del equipo Scrum

### 2.2. Historias de Usuario

### 2.3. Sprint Reviews

### 2.4. Sprint Retrospectives

### 2.5. Sprint Plannings

### 2.6. Product Backlog

### 2.7. Sprint Backlog

### 2.8. Descripción del contenido del repositorio en github

## 3. Otras tareas de gestión del proyecto

## 4. Código

El generador puede responder correctamente a una petición y, aun así, proponer más horas de las que caben en la semana. Por eso el proyecto comprueba por separado el cálculo del plan, las operaciones que modifican datos y lo que ve el alumno en pantalla. Este apartado recoge el diseño de esas pruebas, su uso durante el desarrollo y los resultados obtenidos.

## Diseño y elección de casos

| Parte del producto | Cómo se comprueba | Ejemplo y resultado esperado |
|---|---|---|
| Motor de planificación | Pruebas unitarias con `unittest`. Se llama a la función de reparto con una semana fija y datos construidos para el caso. | Una asignatura pide 600 minutos. Con siete huecos de una hora, el resultado debe contener 420 minutos asignados y 180 de déficit. El caso comprueba ambas cantidades. [Prueba del reparto](../../tests/test_reparto_horas.py) |
| API y persistencia | Pruebas de integración con el cliente de Flask y SQLite temporal. Se ejercita la ruta con datos conocidos y se comprueba su efecto. | En HU04 se prueban ayer, hoy y mañana tanto al crear como al editar actividades. Para una migración se parte de un esquema antiguo y se comprueba la conservación de datos después de inicializarlo dos veces. [Pruebas de la aplicación](../../tests/test_app.py) |
| Interfaz semanal | Jest ejecuta el JavaScript con un documento simulado por jsdom. Las respuestas HTTP se controlan desde la prueba. | Si falla la regeneración de un horario, el alumno debe conservar el anterior. Otro caso comprueba que al recargar se recuperen tanto las sesiones como sus parámetros. [Pruebas del plan](../../tests/plan.test.js) |

## Cómo se utilizaron durante el desarrollo

El historial deja ver tres usos distintos. Al incorporar los descansos al plan se añadieron pruebas sobre su representación en pantalla. Al cambiar el formulario de asignaturas se actualizaron las aserciones para comprobar que la petición enviase el valor previsto para el color automático. Y al detectar un problema de aislamiento en la revisión técnica, se corrigió el propio ejecutor: ahora configura una base temporal antes de importar las pruebas y verifica qué archivo está utilizando Flask. Esta última comprobación protege los datos de desarrollo incluso cuando la aplicación inicializa el esquema al arrancar. [Descansos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f055f10) · [Edición de asignaturas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/4e996cb) · [Aislamiento de SQLite](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f45cf9d)

## Resultados y alcance de la cobertura

| Comprobación sobre `26baf82` | Resultado |
|---|---|
| Backend con el ejecutor del proyecto | 216 pruebas superadas |
| Frontend con Jest | 166 pruebas superadas en 10 suites |
| Cobertura de sentencias de Python sobre `app.py`, `planificador.py` y `backend/` | 1.341 de 1.427 sentencias ejecutadas, 86 sin ejecutar (94 % redondeado) |

El desglose ayuda a interpretar el total. El motor de planificación alcanzó el 97 % y el módulo compartido `backend/utils.py` quedó en el 76 % (15 de 62 sentencias sin ejecutar). Esta medición incluye las rutas separadas por dominio. Mide sentencias ejecutadas; la cobertura de ramas y la de JavaScript quedan fuera de ese porcentaje.

El recuento de Jest también requiere una precisión. En la revisión examinada, el caso «fallo de la API se muestra al usuario» del reto de ajedrez prepara un fallo simulado y termina sin comprobar el mensaje. Jest lo incluye entre los 166 casos superados, pero ese resultado deja abierta la comprobación de qué ve el alumno cuando falla el servicio. Las pruebas con jsdom tampoco verifican el aspecto visual en un navegador real. [Caso de ajedrez](../../tests/daily-chess.test.js)

## Reproducción

Desde la raíz de la revisión indicada, con un entorno virtual Python activo y Node.js 20 o posterior:

```sh
python -m pip install -r requirements-dev.txt
python -m coverage run --source=backend,app,planificador -m tests.run_tests
python -m coverage report -m
npm install --no-package-lock
npm run test:frontend
```

Para ejecutar el backend sin medir cobertura se utiliza `python tests/run_tests.py`. Los resultados anteriores corresponden al código del 8 de diciembre. La versión que finalmente se etiquete tendrá su propio registro en la [verificación de la release](Verificacion-de-la-release.md).
## 5. Uso de IA Generativa

## 6. Descripción del trabajo realizado por cada miembro del grupo
