# Arquitectura y diseño técnico

## 1. Idea general

Elegimos una aplicación web sencilla, sin separar el servidor en varios servicios. El navegador muestra HTML y CSS; JavaScript recoge las acciones del usuario y llama a Flask; Flask comprueba la sesión y trabaja con SQLite.

```text
Navegador
  ├── HTML (templates/)
  ├── CSS y JavaScript (static/)
  └── fetch / JSON
          |
          v
     Flask (app.py)
       ├── Rutas de páginas
       ├── Registro y login
       ├── API de cuentas, To-Dos, asignaturas, temas y actividades
       ├── API de horarios, recordatorios y perfil
       ├── API de vista previa semanal ── planificador.py
       └── API de ajedrez ── proveedor externo / reserva local
          |
          v
     SQLite (todos.db)
```

No usamos React, Spring, Java ni un servidor de base de datos separado. La aplicación funciona con Python, Flask, JavaScript, HTML, CSS y SQLite. Para pruebas tenemos unittest y Jest/jsdom.

## 2. Dónde está cada cosa

| Archivo/carpeta | Responsabilidad |
|---|---|
| `app.py` | Crear Flask, conectar con SQLite, gestionar sesión, definir endpoints y validar entradas |
| `planificador.py` | Generar la vista previa de un plan de siete días |
| `templates/index.html` | Dashboard y secciones de To-Dos, asignaturas, horarios y planificador |
| `templates/login.html` | Formulario y lógica de acceso |
| `templates/registro.html` | Formulario y lógica de registro |
| `static/app.js` | Interacciones del dashboard, peticiones a la API y actualización del contenido |
| `static/horario.js`, `static/tareas.js` | Interfaz de horarios, disponibilidad, tareas, entregas y exámenes |
| `static/plan.js` | Configuración, visualización y almacenamiento local del plan semanal y bloqueos |
| `static/daily-chess.js`, `static/avatar-flags.js` | Reto de ajedrez y selector de escudos |
| `static/style.css` | Diseño de las páginas |
| `requirements.txt` | Dependencia Flask |
| `package.json` | Comandos y dependencias de pruebas de JavaScript |
| `tests/` | Pruebas de backend y frontend y explicación de ejecución |
| `docs/` | Requisitos, decisiones y documentación del proyecto |

## 3. Qué pasa al usar una funcionalidad

### Ejemplo: generar una semana

1. El usuario elige la fecha inicial, la franja diaria, la duración de sesión y el descanso; los parámetros y bloqueos puntuales se guardan en `localStorage`.
2. `static/plan.js` envía esos datos a `POST /api/plan/semana`.
3. Flask obtiene las asignaturas, tareas planificadas, clases y días libres de la cuenta autenticada.
4. `planificador.py` genera siete días. Intenta cubrir los objetivos en minutos y reparte el tiempo sobrante según prioridad y dificultad. El resultado distingue objetivo, minutos asignados y déficit; un examen utiliza el objetivo de su asignatura en vez de sumar una reserva propia.
5. El navegador presenta sesiones, bloqueos y descansos en orden horario, conserva la vista previa y actualiza el resumen de Inicio. La franja general y los bloqueos puntuales no equivalen a la disponibilidad recurrente de HU02.

La respuesta declara `vista_previa: true`: las sesiones generadas no se guardan en SQLite y no existe todavía un flujo para completarlas o replanificarlas.

### Ejemplo: crear una asignatura

1. El usuario escribe el nombre en la sección de asignaturas.
2. JavaScript envía `POST /api/asignaturas` con `{"nombre":"Probabilidad"}`.
3. Flask comprueba que existe una sesión iniciada y que el nombre es válido.
4. Inserta la asignatura en SQLite asociada al `usuario_id` de esa sesión.
5. Devuelve un JSON con el identificador y el nombre.
6. JavaScript refresca la lista.

El navegador no se conecta directamente a SQLite. La base de datos se consulta siempre desde Python.

### Ejemplo: iniciar sesión

El formulario llama a `POST /api/login`. El servidor busca la cuenta por correo, compara la contraseña enviada con el hash guardado usando Werkzeug y almacena en la sesión el ID, el nombre y el correo del usuario. Después la página principal puede mostrar información de esa cuenta.

### Ejemplo: acceso a recursos privados

Las APIs de To-Dos y asignaturas usan `login_required`. Para acceder a una tarea o asignatura concreta, las consultas incorporan tanto el identificador del recurso como el identificador de la sesión. Si el recurso no está disponible para esa cuenta, la API responde 404 en las operaciones que lo contemplan.

## 4. Decisiones que hemos tomado

**Flask** nos deja hacer el servidor sin una estructura excesivamente grande para el tamaño del proyecto. **SQLite** es suficiente para la versión local y evita tener que instalar y mantener otro servidor. **JavaScript con fetch** comunica la interfaz con la API mediante HTTP y JSON. **GitHub** nos permite mantener código, historial, issues y documentación.

Estas decisiones se revisarán si los requisitos cambian. Ahora mismo nos sirven para avanzar con una única rama `main`, como hemos acordado.

## 5. Decisiones y mejoras pendientes

La versión de entrega se ejecuta en local. El equipo aplazó el alojamiento público y mantuvo la entrega mediante una release. Consulta el [arranque en la memoria](../entrega-final/Memoria%20Final.md#cómo-ejecutar-studyplan-en-local).

El archivo `app.py` reúne por ahora muchas responsabilidades. Si sigue creciendo, puede tener sentido dividir rutas, acceso a datos y lógica de negocio, especialmente cuando llegue la generación de horarios.

Para un despliegue real habría que sacar la clave de sesión del código, desactivar `debug=True`, revisar la protección de peticiones que cambian datos y configurar copias de seguridad. La configuración actual es de desarrollo local, no una recomendación de despliegue público.

## 6. Siguiente ampliación prevista

Las ampliaciones aún pendientes incluyen persistir sesiones y su estado, permitir editar sesiones individualmente, replanificar las no realizadas, importar horarios desde imágenes y calcular estadísticas a partir de sesiones completadas.

El reto de ajedrez se sirve desde Flask. Se solicitan cinco problemas diarios al proveedor Chess Puzzle API; si el proveedor falla o devuelve datos incompletos, el servidor usa cinco problemas locales de reserva. Las soluciones permanecen en el servidor y la API diaria no las incluye en su respuesta.

Para los detalles de las tablas actuales ver [Modelo de datos](03-Base-de-datos.md). Para el contrato HTTP ver [API](04-API.md).
