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

Al probar el planificador nos interesaba comprobar tres cosas: cómo reparte las horas, qué datos guarda la aplicación y qué horario acaba viendo el usuario. Un fallo en cualquiera de las tres puede dejar un plan que a primera vista parece correcto. Por eso usamos pruebas distintas para cada parte.

### 4.1. Cómo elegimos los casos de prueba

Para el **reparto de horas** escogimos ejemplos cuyo resultado pudiéramos calcular a mano. En uno de ellos una asignatura necesita 600 minutos y solo hay una hora libre al día durante una semana. Al llamar al generador comprobamos dos cantidades con `unittest`: que asigna 420 minutos y que deja 180 pendientes. Si solo mirásemos que ha generado siete días, se nos podría pasar un error en la suma. [Pruebas del reparto](../../tests/test_reparto_horas.py)

Para las **rutas de Flask** usamos su cliente de pruebas y una base SQLite temporal. En HU04 probamos qué ocurre al crear y al editar una actividad con fecha de ayer, de hoy y de mañana. Elegimos las tres fechas porque el fallo puede estar justo en el límite: rechazar ayer está bien, pero rechazar hoy impediría apuntar una entrega para ese mismo día. Tambien comprobamos qué pasa al actualizar una base antigua: la inicializamos dos veces y verificamos que conserva los datos. [Pruebas de la aplicación](../../tests/test_app.py)

Para la **interfaz** usamos Jest y jsdom. Podemos preparar las respuestas que recibiría el navegador y comprobar qué ocurre al interactuar con la página. Por ejemplo, si el alumno ya tiene un horario y falla la petición para generar otro, debe seguir viendo el anterior. Otro caso comprueba que al recargar la página recupera tanto el horario como los parámetros que eligió. La tabla de trazabilidad recoge las HU que revisamos y el nombre del test donde se puede comprobar cada caso. [Pruebas de la interfaz](../../tests/plan.test.js) · [Tabla de HU y pruebas](04-Codigo-y-pruebas.md#trazabilidad-entre-historias-y-pruebas)

### 4.2. Cómo usamos las pruebas durante el proyecto

Al añadir los descansos al calendario tuvimos que distinguir dos situaciones que se parecen en pantalla. Si hay dos sesiones seguidas, debe aparecer el descanso entre ellas. Si después de la primera sesión hay un bloqueo, mostrar ahí otro descanso daría una idea equivocada del horario. Dejamos un caso para cada situación. Más adelante, al incorporar el color automático de las asignaturas, ajustamos las pruebas de edición para comprobar también el valor del color que el formulario enviaba al servidor. [Descansos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f055f10) · [Edición de asignaturas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/4e996cb)

La revisión técnica también nos llevó a cambiar la forma de arrancar las pruebas. Como Flask puede inicializar la base de datos al importar la aplicación, la ruta de SQLite debe estar configurada **antes** de cargar los tests. El ejecutor crea una carpeta temporal, configura la ruta y comprueba que Flask está usando ese archivo. Así podemos repetir la suite sin tocar la base de desarrollo. [Corrección del aislamiento](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f45cf9d) · [Ejecutor de pruebas](../../tests/run_tests.py)

### 4.3. Resultados y límites

El 8 de diciembre quedaron registradas dos ejecuciones. Indicamos el commit en cada fila para que se pueda localizar el código exacto que se probó. [Registro de ejecuciones](../../tests/README.md#resultados-registrados)

| Commit | Python | Jest | Cobertura de sentencias de Python |
|---|---:|---:|---|
| `26baf82` | 216 superadas | 166 superadas en 10 suites | 1.341 de 1.427 sentencias ejecutadas, un 94 % redondeado |
| `de23032` | 217 superadas | 166 superadas en 10 suites | Sin medición publicada para esta revisión |

La medición incluye `app.py`, `planificador.py` y los módulos de `backend/`. El motor de planificación alcanzó el 97 %. En `backend/utils.py` quedaron 15 de 62 sentencias sin ejecutar (76 % de cobertura). El porcentaje cuenta las sentencias de Python ejecutadas durante las pruebas. La cobertura de ramas y la del código JavaScript quedan fuera de esa cifra.

Al revisar los tests encontramos un ejemplo de por qué conviene leer también las comprobaciones. En el reto de ajedrez hay un caso llamado «fallo de la API se muestra al usuario». Prepara una respuesta fallida y termina sin comprobar qué mensaje aparece. Aunque Jest lo cuenta entre los aprobados, queda pendiente verificar ese mensaje. Ademas, jsdom simula la página: para comprobar cómo se ve en un navegador real hace falta abrir la aplicación. [Prueba del reto de ajedrez](../../tests/daily-chess.test.js)

### 4.4. Cómo repetir las pruebas

Desde la raíz del proyecto, con el entorno virtual de Python activado y Node.js 20 o posterior:

```sh
python -m pip install -r requirements-dev.txt
python -m coverage run --source=backend,app,planificador -m tests.run_tests
python -m coverage report -m
npm install --no-package-lock
npm run test:frontend
```

Para ejecutar solo el backend sin medir cobertura basta con `python tests/run_tests.py`. Cuando se etiquete la versión de entrega, los resultados de esa revisión se recogerán en la [verificación de la release](Verificacion-de-la-release.md).

## 5. Uso de IA Generativa

## 6. Descripción del trabajo realizado por cada miembro del grupo
