# Guía de Revisión Técnica Formal (RTF) — IS1 Planificador de Estudios

## 1. Propósito del documento

Esta guía tiene como objetivo facilitar la verificación funcional y técnica de la aplicación **IS1 - Planificador de Estudios** durante la Revisión Técnica Formal (RTF). Describe cómo poner en marcha el entorno local, las credenciales de prueba recomendadas, el recorrido de validación por las funcionalidades implementadas y los resultados esperados en cada paso.

---

## 2. Requisitos previos y arranque de la aplicación

Usa el [arranque local del apartado 2.8 de la Memoria Final](../../entrega-final/Memoria%20Final.md#cómo-ejecutar-studyplan-en-local), con comandos para PowerShell y macOS/Linux. La aplicación no requiere Node.js para iniciarse. No se ofrece un servidor público de la entrega.

## 3. Usuario de prueba

Al arrancar se crea `todos.db` local. Abre [http://127.0.0.1:5000](http://127.0.0.1:5000) y registra una cuenta ficticia propia desde `/registro`. Puedes usar un correo como `revisor@example.test` y una contraseña nueva elegida por ti. No necesitas credenciales del equipo ni enviar ningún correo para el registro.

## 4. Recorrido recomendado y resultados esperados

A continuación se detalla el flujo de comprobación ordenado por módulos funcionales:

| Paso | Funcionalidad (HU) | Acción a realizar | Resultado esperado |
| :--- | :--- | :--- | :--- |
| **1** | **Registro e Inicio de Sesión** (`HU20`, `HU21`) | Registrar el usuario de prueba indicado en la sección 3 e iniciar sesión. | Creación exitosa de la cuenta con contraseña guardada como hash, inicio de sesión activo y acceso al panel principal (Dashboard). |
| **2** | **Gestión de Asignaturas y Temario** (`HU01`, `HU12`, `HU23`, `HU26`) | Crear dos asignaturas (ej. *Ingeniería del Software I* con dificultad **Alta** y prioridad **Alta**, y *Bases de Datos* con dificultad **Media**). Acceder al apartado individual de una asignatura y añadir 2 temas al temario. | Las asignaturas se guardan en SQLite y aparecen en el listado. Cada materia dispone de su vista individual donde se persisten los temas añadidos. |
| **3** | **Tareas y Entregas** (`HU04`) | Dentro de una asignatura, crear una tarea con fecha límite futura y tiempo estimado (ej. `2` horas). A continuación, intentar crear una tarea con fecha anterior al día actual. | La tarea con fecha válida se registra y muestra correctamente. El sistema rechaza la fecha pasada mostrando un aviso de validación. |
| **4** | **Horario de Clases** (`HU05`) | Acceder a la sección de horario y registrar una clase (ej. *Lunes de 10:00 a 12:00*). Intentar añadir otra clase en el mismo día de *11:00 a 13:00*. | La primera franja se dibuja en la cuadrícula semanal. El sistema impide guardar la segunda franja por solapamiento horario. |
| **5** | **Panel de Recordatorios** (`HU19`) | Regresar al **Dashboard** principal tras registrar tareas y fechas próximas. | El panel muestra de forma visible los recordatorios de próximas entregas y eventos ordenados por cercanía. |
| **6** | **Lista de To-Dos Rápidos** (`HU27`) | Crear dos notas, completar una y combinar una búsqueda parcial con «Pendientes» o «Completadas». Borrar el texto y recargar. | La búsqueda y el estado filtran la misma lista, borrar el texto respeta el estado seleccionado y los registros guardados se conservan. |
| **7** | **Plan de estudio** (`HU06`, `HU07`) | Elegir una semana y una franja diaria; generar el plan. Añadir un bloqueo puntual y volver a generarlo. | Se muestra una vista previa de siete días con sesiones ordenadas por hora; el bloqueo aparece en naranja y los descansos entre sesiones en verde. La vista se conserva en el mismo navegador, no como sesiones en SQLite. |
| **8** | **Reto diario de ajedrez** (`HU44`) | Abrir **Ajedrez**, comprobar que hay cinco ejercicios y usar una pista, una respuesta incorrecta y una correcta. | Se dibuja el tablero, una respuesta incorrecta no aumenta el progreso y una correcta avanza el ejercicio. El cliente no recibe la solución. El fallback por caída de la API se comprueba mediante `tests/test_chess_api.py`, no provocando una caída real del proveedor. |
| **9** | **Cierre de Sesión y Seguridad** (`HU21`) | Pulsar en **Cerrar sesión** e intentar acceder manualmente a la ruta principal (`http://127.0.0.1:5000/`). | La sesión se destruye correctamente y cualquier intento de acceso sin autenticar redirige a la pantalla de inicio de sesión. |

---

## 5. Ejecución de pruebas automatizadas

Para verificar la integridad del código mediante las baterías de pruebas unitarias del repositorio:

### Pruebas del Backend (`unittest`)
```powershell
.\.venv\Scripts\python.exe tests/run_tests.py
```
**Resultado esperado:** Ejecución de todos los módulos `test_*.py`, incluidos planificación, recordatorios, escudos y ajedrez, con estado final `OK`.

### Pruebas del Frontend (`Jest` + `jsdom`)
```powershell
npm.cmd install --no-package-lock
npm.cmd run test:frontend
```
**Resultado esperado:** Todas las suites descubiertas por Jest deben pasar. Consulta los [resultados por versión](../../../tests/README.md#resultados-registrados). Las respuestas del frontend están simuladas; esto no comprueba proveedores externos en vivo.

---

## 6. Documentación adicional del repositorio

- `README.md`: Visión general del proyecto, pila tecnológica y estado por Sprints.
- [Catálogo de historias](../../entrega-final/Historias-de-usuario.md): Definición y criterios de aceptación del Product Backlog.
- `docs/tecnica/README.md`: Documentación técnica detallada (arquitectura, modelo de datos SQLite y endpoints REST).
