# Manual de instalación y uso

## 1. Antes de empezar

Este manual sirve para ejecutar la versión actual del Planificador de Estudios en un ordenador. La aplicación se desarrolla como proyecto de IS1 y, por ahora, la usamos en local. No hace falta instalar SQLite por separado.

Necesitamos:
- Python 3.10 o una versión posterior.
- Git si vamos a clonar el repositorio.
- Un navegador.
- Node.js 20 o posterior y npm **solo si queremos ejecutar las pruebas de JavaScript**.
- Conexión a Internet para cargar puzzles y escudos externos; el ajedrez dispone de puzzles locales de reserva.

## 2. Descargar el proyecto

Para evaluar la entrega, abre [Releases de GitHub](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/releases), descarga **Source code (zip)** de la versión indicada y descomprímelo. Abre una terminal en la carpeta que contiene `app.py` y `requirements.txt`. No hace falta Git para usar el ZIP.

Si estás desarrollando el proyecto, también puedes clonar el repositorio:

```bash
git clone https://github.com/Qpalmer45/IS1-Planificador-de-Estudios.git
cd IS1-Planificador-de-Estudios
```

Antes de actualizar un clon con `git pull`, comprueba si tienes cambios locales.

## 3. Instalar lo necesario para el servidor

**Windows (PowerShell)**

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

**macOS o Linux**

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python app.py
```

En la primera ejecución se instala Flask y se crea `todos.db` en la carpeta del proyecto. En los siguientes arranques basta con el último comando de tu sistema. Abre **http://127.0.0.1:5000** desde el mismo ordenador y deja la terminal abierta. Para detener Flask pulsa **Ctrl+C**. La [Memoria Final](../entrega-final/Memoria%20Final.md#cómo-ejecutar-studyplan-en-local) recoge el mismo recorrido breve para la evaluación.

## 4. Primer uso de la aplicación

1. Entramos en la dirección local. Si no hemos iniciado sesión, la aplicación nos lleva a la pantalla de acceso.
2. Pulsamos **Regístrate aquí**, escribimos nombre, correo y contraseña, y confirmamos la contraseña.
3. Tras crear la cuenta entramos al panel principal.
4. Desde **To-Dos** podemos crear, editar, completar y borrar tareas rápidas. El buscador encuentra coincidencias parciales por título sin distinguir mayúsculas y se combina con el filtro de estado.
5. Desde **Asignaturas** podemos añadir materias, ajustar dificultad, prioridad y objetivo semanal, gestionar temas y abrir el apartado individual.
6. Desde **Tareas** podemos registrar tareas y entregas con plazo y estimación. Un examen requiere una asignatura y su preparación usa las horas objetivo de esa materia.
7. En **Horario** podemos registrar clases y períodos libres; se rechazan clases que se solapan.
8. En **Plan de estudio** elegimos la semana, la franja diaria, duración y descanso; podemos añadir bloqueos puntuales y generar una vista previa semanal.
9. **Inicio** muestra recordatorios configurables, métricas y el resumen del último plan semanal. Las funciones se abren desde el menú: se retiró el catálogo de tarjetas, no los módulos. En **Ajedrez** hay cinco ejercicios diarios; si falla Chess Puzzle API se utilizan puzzles locales de reserva. Los escudos requieren el proveedor de datos de ESPN.
10. Para salir utilizamos la opción de cerrar sesión. Después podemos entrar de nuevo con el correo y contraseña.

El nombre es opcional a nivel de API, aunque el formulario lo presenta como campo de registro. Los datos de cuenta, asignaturas, horarios y actividades se guardan en SQLite y se asocian a la cuenta. Las preferencias y bloqueos del plan, y la vista previa generada, se guardan en `localStorage` del navegador: no se sincronizan entre dispositivos ni se guardan como sesiones en la base de datos.

## 5. Límites conocidos

El planificador genera una **vista previa**, no un historial persistente. No permite marcar sesiones como realizadas, editar una sesión individual ni replanificar automáticamente las que no se han realizado. Tampoco se importan horarios a partir de imágenes ni se calculan estadísticas a partir de sesiones completadas.

Los objetivos semanales de las asignaturas y actividades compiten por las franjas con las tareas/entregas en modo automático (objetivo semanal 0). El reparto considera el tiempo ya asignado y la urgencia del plazo; las asignaturas se ponderan por prioridad y dificultad. Si quedan huecos, se siguen repartiendo entre las actividades pendientes y las asignaturas. Los exámenes se preparan dentro del tiempo de su asignatura asociada.

Los puzzles de reserva permiten usar el tablero cuando falla el proveedor externo, pero no demuestran que la integración externa esté disponible en todo momento. Las operaciones de escudos tampoco están disponibles si ESPN falla y no hay caché.

## 6. Ejecutar pruebas

Pruebas del backend:

```bash
python tests/run_tests.py
```

Para el frontend necesitamos tener Node y npm. En Windows:

```powershell
npm.cmd install --no-package-lock
npm.cmd run test:frontend
```

Para lanzar las dos suites, después de instalar dependencias:

```powershell
npm.cmd run test:all
```

En Linux/macOS usa `npm` en lugar de `npm.cmd`. La [Memoria Final](../entrega-final/Memoria%20Final.md#53-resultados-y-límites) registra **219 pruebas Python y 171 Jest** tras integrar HU27 y HU41. Son resultados de esa revisión, no una confirmación de la etiqueta definitiva ni de los servicios externos en vivo.

Hay información más detallada en [tests/README.md](../../tests/README.md).

## 7. Problemas habituales

**No reconoce Python:** comprobar instalación y probar `py --version` en Windows o `python3 --version` en Linux/macOS.

**Falta Flask:** instalar dependencias con el Python que realmente estamos usando para ejecutar `app.py`.

**Puerto ocupado:** puede haber otro servidor iniciado en el 5000; detenerlo antes de volver a arrancar.

**Aparece «not a git repository»:** el terminal no está dentro de la carpeta clonada. Primero usar `cd IS1-Planificador-de-Estudios`.

**No aparece una asignatura o To-Do:** comprobar que hemos iniciado sesión con la misma cuenta; los datos se separan por usuario.

**La base de datos no contiene nuestros datos:** revisar desde qué copia del proyecto se está ejecutando el programa, porque `todos.db` se ubica junto a `app.py`.

## 8. Aviso para el equipo

`app.py` lee la clave de sesión de la variable de entorno `FLASK_SECRET_KEY`; si no existe, genera una aleatoria en cada arranque, de modo que al reiniciar el servidor local hay que volver a iniciar sesión. La depuración está desactivada por defecto; para activarla en local, definir `FLASK_DEBUG=1` antes de ejecutar `python app.py`. El equipo acordó no desplegar en un servidor por el momento. Si se retoma esa opción en el futuro, hay que definir `FLASK_SECRET_KEY` en el servidor y seguir [la guía de despliegue](../referencia/DESPLIEGUE_GRATUITO.md).

Cuando cambiemos la interfaz o añadamos funciones, actualizaremos este manual con los pasos que realmente se pueden seguir.
