# IS1 - Planificador de Estudios

**StudyPlan — Planificador de Estudios** es la denominación del producto. Usamos «StudyPlan» para referirnos a la aplicación y «Planificador de Estudios» para identificar el proyecto académico.

**Entrega final.** El 15 de diciembre era el objetivo interno del Sprint Final. La entrega oficial es el **18 de diciembre**, mediante una [release de GitHub](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/releases). El equipo aplazó el despliegue público; la aplicación se evalúa en local. Consulta el [cierre del Sprint Final](docs/entrega-final/Cierre-del-Sprint-Final.md) y el [índice de evidencias](docs/entrega-final/Indice-de-evidencias.md).

El [índice de documentación](docs/README.md) explica qué hay en cada carpeta y qué materiales son de consulta opcional.

## Descripción

Aplicación web desarrollada para la asignatura **Ingeniería del Software I**.

El objetivo del proyecto es crear un planificador de estudios capaz de generar automáticamente un horario de estudio personalizado a partir de la información proporcionada por el usuario, como sus asignaturas, disponibilidad, horario de clases, exámenes y tareas.

## Objetivos

- Facilitar la organización del estudio.
- Generar automáticamente planes de estudio personalizados.
- Tener en cuenta clases, disponibilidad, exámenes y entregas.
- Priorizar el estudio según las fechas límite, los exámenes y la prioridad y dificultad de cada asignatura.
- Permitir ajustar la franja, los bloqueos y las preferencias y volver a generar el plan. La edición de sesiones individuales queda fuera de esta entrega.

## Funcionalidades principales

- Gestión de asignaturas (dificultad, prioridad, horas semanales objetivo y temario).
- Registro de exámenes, tareas y entregas con fecha límite.
- Introducción del horario semanal de clases y días no lectivos.
- Generación automática del plan de estudio semanal.
- Panel de recordatorios con antelación configurable por usuario.
- Lista de To-Dos rápidos con búsqueda parcial por título y filtro por estado.
- Juegos para los descansos: ajedrez diario con reserva local, Sudoku, 2048 y Simon.

## Tecnologías

Pila tecnológica utilizada para la aplicación web:

- **Lenguaje:** Python 3
- **Backend:** Flask
- **Frontend:** HTML5, CSS3 y JavaScript moderno
- **Base de datos:** SQLite (módulo estándar `sqlite3` de Python)
- **Pruebas del backend:** `unittest`
- **Pruebas del frontend:** Jest y jsdom (Node.js 20 o posterior)
- **Control de versiones:** Git & GitHub

## Metodología

El proyecto se desarrolla utilizando **Scrum** con objetivos y fechas recogidos en los [backlogs de cada sprint](docs/sprint-backlogs/), organizando el trabajo mediante **GitHub Issues** y **GitHub Projects**.

El [extracto público del tablero](docs/entrega-final/Extracto-del-tablero.md) resume el estado de las issues. Las columnas del tablero privado son `Product backlog → Sprint backlog → In Progress → In revision → Done`. `Done` incluye tanto historias terminadas como absorbidas.

## Product Backlog

El [Product Backlog](docs/scrum/Indice-backlog.md) reúne 48 historias: 21 terminadas, nueve absorbidas y 18 abiertas. El [catálogo](docs/entrega-final/Historias-de-usuario.md) indica los criterios de aceptación y enlaza las issues. El [anexo de alcance](docs/entrega-final/HU-fuera-de-la-entrega.md) documenta las 18 historias que quedan fuera.

## Equipo

- Joaquín Palmer Pifarré
- Antonio Bucciarelli Imbrondone
- Yong Sheng Zhou Zhou
- Pablo Hernández Roldán
- Andrés Fernández Cordero

## Cómo poner en marcha la aplicación

**1. Preparar la carpeta.** En [Releases de GitHub](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/releases), elige la versión indicada en la entrega y descarga **Source code (zip)**. Descomprime el ZIP y abre una terminal en la carpeta que contiene `app.py` y `requirements.txt`. Para iniciar la aplicación solo hace falta **Python 3.10 o superior**; no hace falta instalar Node.js, abrir un IDE ni acceder a un servidor público.

**2. Instalar las dependencias e iniciar la aplicación.** Ejecuta el bloque de tu sistema. Las dos primeras líneas solo hacen falta la primera vez en esa carpeta.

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

**3. Abrir la aplicación.** Cuando la terminal muestre `Running on http://127.0.0.1:5000`, deja la terminal abierta y entra en [http://127.0.0.1:5000](http://127.0.0.1:5000) desde el navegador del mismo ordenador. La primera vez, crea una cuenta de prueba desde el formulario de registro. La base SQLite se crea en esa carpeta al arrancar; no hacen falta credenciales del equipo ni una base de datos externa. Desde Inicio se puede abrir To-Dos, Asignaturas, Horario o el Plan de Estudio.

Para detener la aplicación pulsa **Ctrl+C** en la terminal. Si el puerto 5000 está ocupado, detén la otra instancia antes de volver a ejecutar el último comando. El [manual de instalación y uso](docs/tecnica/05-Manual-instalacion-y-uso.md) recoge instrucciones adicionales.

### Pruebas

Las pruebas del backend usan `unittest` y no requieren instalar Node.js:

```powershell
.\.venv\Scripts\python.exe tests/run_tests.py
```

Para las pruebas del frontend sí necesitas **Node.js 20 o posterior**. Desde la raíz del repositorio:

```powershell
npm.cmd install --no-package-lock
npm.cmd run test:frontend
```

También puedes lanzar ambas suites con `npm.cmd run test:all` una vez instaladas las dependencias del frontend.

## Estructura del proyecto

```text
IS1-Planificador-de-Estudios/
├── app.py                # Punto de entrada Flask y registro de blueprints
├── backend/              # Rutas por dominio, autenticación y acceso a SQLite
├── planificador.py       # Motor de generación automática del plan de estudio semanal
├── requirements.txt      # Dependencias de Python (Flask)
├── package.json          # Dependencias y comandos Jest del frontend
├── todos.db              # Base de datos SQLite local (se genera automáticamente)
├── static/
│   ├── app.js            # Lógica cliente principal: dashboard, asignaturas y To-Dos
│   ├── horario.js        # Cuadrícula semanal de clases y días libres
│   ├── plan.js           # Interfaz y persistencia local del plan de estudio
│   ├── tareas.js         # Gestión de tareas, entregas y exámenes
│   ├── daily-chess.js    # Reto diario de ajedrez
│   ├── avatar-flags.js   # Selector visual de avatar y banderas
│   ├── theme.js          # Gestión de tema claro/oscuro
│   └── style.css         # Estilos visuales y diseño responsivo
├── templates/
│   ├── index.html        # Panel principal (Dashboard) y módulos de la aplicación
│   ├── login.html        # Pantalla de inicio de sesión (HU21)
│   └── registro.html     # Pantalla de creación de cuenta (HU20)
├── tests/
│   ├── test_*.py         # Pruebas unitarias del backend con unittest
│   ├── *.test.js         # Pruebas del frontend con Jest y jsdom
│   └── README.md         # Instrucciones y alcance de las pruebas
└── docs/                 # Historias de usuario, registros de cambios, sprints y documentación técnica
```

## Documentación técnica y de usuario

La documentación detallada se encuentra en [docs/tecnica/](docs/tecnica/README.md) e incluye requisitos y alcance, arquitectura, base de datos, API de Flask y manual de instalación y uso.

### Revisiones técnicas formales (RTF)

Para la verificación funcional y pruebas paso a paso de la aplicación, consulta la [Guía de Revisión Técnica Formal (RTF)](docs/rtf/guias/guia-revision-rtf.md).

El [informe de RTF del Grupo 4](docs/Informe-RTF-Planificador-de-Estudios.pdf) recoge la revisión recibida. Consulta también el [acta del Grupo 4](docs/rtf/Acta_RTF_Planificador_de_Estudios_Grupo-4.md) y la [guía de resolución de hallazgos](docs/rtf/guias/Guia-resolucion-RTF.md).

La [RTF original del Grupo 5](docs/rtf/Informe_RTF_Planificador_de_Estudios_Grupo-5.pdf) y el [acta de la reunión](docs/rtf/Acta_RTF_Planificador_de_Estudios_Grupo-5.md) recogen la otra revisión recibida. El acta disponible es un borrador; las acciones propuestas se detallan en la [guía de correcciones](docs/rtf/guias/Guia-correcciones-RTF-Planificador_Grupo-5.md).

## Estado del proyecto

- **Sprint 1 (Finalizado):**
  - Definición del Product Backlog inicial (Historias de Usuario en GitHub Issues), análisis INVEST y configuración del tablero Kanban en GitHub Projects.
- **Sprint 2 (Finalizado):**
  - **HU20 - Registro:** Creación de cuentas con hash seguro de contraseñas.
  - **HU21 - Inicio de sesión:** Autenticación con sesiones seguras y control de acceso.
  - **HU27 - Lista de To-Dos:** Primera versión de la lista de notas rápidas con CRUD. El filtro por estado y la búsqueda se incorporaron después.
  - **Dashboard:** Panel de inicio con barra de navegación, métricas y pestañas.
- **Sprint 3 (Finalizado):**
  - **HU01 y HU23 - Gestión de asignaturas:** Creación, edición, borrado y apartado individual por materia.
  - **Pruebas unitarias:** Implementación de las suites iniciales de backend (`unittest`) y frontend (`Jest` + `jsdom`).
- **Sprint 4 (Finalizado):**
  - **HU04 - Tareas, entregas y exámenes:** Gestión de actividades con fecha límite, tiempo estimado y validación de fechas. Incluye el registro de exámenes de HU03, que quedó absorbida en esta historia.
  - **HU05 - Horario de clases:** Cuadrícula semanal sin solapamientos.
  - **HU12 - Dificultad y prioridad:** Configuración de dificultad y prioridad de cada asignatura. Las tareas no tienen prioridad propia: el plan las ordena por fecha límite. La prioridad de los To-Dos solo es visual.
  - **HU19 - Recordatorios:** Visualización de próximos eventos y entregas en el panel principal.
  - **HU26 - Temario por asignatura:** Gestión de temas pendientes dentro de cada materia.
  - **HU07 - Calendario semanal:** trasladada al Sprint 5.
- **[Sprint 5](docs/sprint-backlogs/Sprint-5-Backlog.md) (finalizado, 17 de noviembre–1 de diciembre):** generación automática del plan semanal (HU06) y su vista de siete días (HU07), reparto por objetivos de asignatura (HU13), personalización visual y juegos para los descansos.
- **[Sprint Final](docs/entrega-final/Cierre-del-Sprint-Final.md):** búsqueda de To-Dos (HU27), distribución de métricas de Inicio (HU41), retirada de las tarjetas de módulos, seguimiento de RTF y memoria final. La verificación de la etiqueta y la publicación de la release se registran aparte.
- **Alcance de la entrega:** [18 historias fuera de la entrega](docs/entrega-final/HU-fuera-de-la-entrega.md), incluida la disponibilidad recurrente por día, las estadísticas de horas realmente estudiadas y las mejoras específicas de accesibilidad.

## Estado actual y límites

- Los parámetros, bloqueos y la vista previa del plan se conservan en `localStorage` del navegador; no se sincronizan entre dispositivos.
- Todavía no se pueden completar sesiones, editar una sesión generada individualmente ni replanificar sesiones no realizadas.
- Chess Puzzle API es la fuente principal del reto diario. Si falla o no devuelve cinco ejercicios válidos, Flask utiliza cinco puzzles locales de reserva. La prueba automatizada simula esta caída; no valida el proveedor en vivo.
- `app.py` lee la clave de sesión de `FLASK_SECRET_KEY` (si falta, usa una aleatoria por proceso). La depuración está desactivada por defecto. La [guía de alojamiento](docs/referencia/DESPLIEGUE_GRATUITO.md) se conserva para un posible despliegue futuro.

## Contexto académico

Proyecto realizado para la asignatura **Ingeniería del Software I** de la **Universidad Complutense de Madrid**.

Curso **2026-2027**.
