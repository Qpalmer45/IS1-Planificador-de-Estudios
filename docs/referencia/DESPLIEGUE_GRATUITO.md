# Despliegue gratuito del Planificador de Estudios (IS1)

**Fecha de revisión:** 4 de diciembre de 2026  
**Estado para la entrega final:** alojamiento público aplazado por decisión del equipo. Esta guía se conserva como referencia para una publicación futura. La entrega se realiza mediante una release de GitHub y se prueba con el [arranque local de la memoria](../entrega-final/Memoria%20Final.md#cómo-ejecutar-studyplan-en-local).
**Repositorio:** https://github.com/Qpalmer45/IS1-Planificador-de-Estudios  
**Rama:** `main`.

## 1. Objetivo y solución elegida

Si se retoma el despliegue, este procedimiento permite pasar de `http://127.0.0.1:5000` (solo accesible en el propio ordenador) a una URL pública sin mantener el equipo de desarrollo encendido.

**Opción recomendada: PythonAnywhere, plan gratuito.** Ofrece alojamiento WSGI para Flask, una dirección del tipo `https://TU_USUARIO.pythonanywhere.com` y almacenamiento de archivos compatible con SQLite.

**Límites oficiales de la cuenta gratuita (consultados en diciembre de 2026):** 1 aplicación web, 1 worker, 100 segundos de CPU al día, 512 MiB de disco, 2 consolas; la aplicación web expira al cabo de **un mes** y requiere renovación desde el panel. Las cuentas nuevas no tienen MySQL ni tareas programadas gratis. La disponibilidad y las condiciones pueden cambiar, por lo que se debe revisar la página oficial antes de publicar.

Fuentes oficiales:
- https://help.pythonanywhere.com/pages/FreeAccountsFeatures
- https://help.pythonanywhere.com/pages/Flask/
- https://www.pythonanywhere.com/pricing/

**Por qué no GitHub Pages:** solo sirve archivos estáticos; nuestra aplicación necesita ejecutar Python/Flask, autenticar usuarios y acceder a SQLite en el servidor.

## 2. Estado real de nuestra aplicación

- `app.py` crea `app = Flask(__name__)`, registra los blueprints de `backend/` e inicializa SQLite al importarse.
- `backend/db.py` utiliza la base `todos.db` dentro del directorio del repositorio.
- `templates/` contiene las páginas, `static/` el CSS y JavaScript.
- `requirements.txt` incluye Flask 3.x y `tzdata`.
- El bloque `if __name__ == "__main__": app.run(...)` es para desarrollo local y **no** debe ser el proceso público. La depuración está desactivada por defecto y solo se activa con `FLASK_DEBUG=1`. PythonAnywhere usará WSGI.
- El sistema tiene rutas que consultan servicios externos para puzzles de ajedrez y escudos de equipos. Las restricciones de salida a Internet del plan gratuito pueden impedir esas consultas.

No se necesita React, Node.js ni despliegue separado del frontend para servir las páginas existentes. La opción propuesta pretende reutilizar la aplicación actual y su SQLite.

## 3. Preparación antes de publicar

**Clave de sesión.** `app.py` lee la clave de firma de sesión de la variable de entorno `FLASK_SECRET_KEY` (corrección de las RTF: Grupo 4 L-04 y Grupo 5 n.º 7). Si no está definida, genera una clave aleatoria en cada arranque: sirve para desarrollo local, pero las sesiones se pierden al reiniciar. En el servidor hay que definir `FLASK_SECRET_KEY` con una clave aleatoria larga **antes** de importar `app`. La antigua clave fija que estuvo en el repositorio es pública y no debe reutilizarse. Una forma de generar una clave nueva desde una consola Python es:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

No subir nunca esa clave a GitHub, a capturas o a la documentación. Mantener `SESSION_COOKIE_HTTPONLY=True` y `SESSION_COOKIE_SAMESITE="Lax"`; al servir exclusivamente por HTTPS, configurar también `SESSION_COOKIE_SECURE=True`. Comprobar protección CSRF para operaciones autenticadas y revisar permisos de los endpoints antes de exponerlos a internet.

**Datos:** la base `todos.db` del servidor será distinta de la local. La inicialización actual crea las tablas si no existen; no subir una base de desarrollo con información personal. Guardar copias de seguridad privadas de SQLite, especialmente antes de migrar o actualizar el esquema.

**Pruebas previas** (desde la raíz en un entorno con dependencias instaladas):

```bash
python tests/run_tests.py
```

Revisar también las pruebas manuales de registro, login, tareas, asignaturas, planificación y cierre de sesión. El despliegue no subsana fallos de la aplicación.

## 4. Crear el hosting gratis

1. Abrir https://www.pythonanywhere.com/ y crear una cuenta gratuita (elegir, cuando proceda, la región adecuada).
2. Confirmar el correo y acceder al panel de PythonAnywhere.
3. En **Consoles**, abrir una consola **Bash**.
4. Clonar el repositorio público (sustituir solo si cambia el nombre real):

```bash
cd ~
git clone https://github.com/Qpalmer45/IS1-Planificador-de-Estudios.git
cd IS1-Planificador-de-Estudios
```

5. Crear un entorno virtual con una versión de Python disponible y compatible con Flask 3.x. Ejemplo usando Python 3.13 si está disponible:

```bash
python3.13 -m venv ~/venvs/is1
source ~/venvs/is1/bin/activate
python -m pip install -r requirements.txt
```

Si `python3.13` no existe, escoger una versión soportada por el panel y usar esa **misma versión** al crear la aplicación web. No asumir que todas las cuentas ofrecen las mismas versiones.

6. Comprobar que se importan las dependencias:

```bash
python -c "import flask; print(flask.__version__ if hasattr(flask, '__version__') else 'Flask instalado')"
```

No arrancar `python app.py` como método de publicación: eso inicia el servidor local de desarrollo.

## 5. Conectar Flask a la web pública (WSGI)

1. En PythonAnywhere abrir **Web** > **Add a new web app**.
2. Elegir **Manual configuration** y la misma versión de Python utilizada en el entorno virtual.
3. En el campo **Virtualenv**, indicar `/home/TU_USUARIO/venvs/is1` (adaptar a tu cuenta).
4. En **Code** abrir el enlace del **WSGI configuration file** y sustituir el contenido de ejemplo por lo siguiente (adaptar `TU_USUARIO`):

```python
import os
import sys

project_path = "/home/TU_USUARIO/IS1-Planificador-de-Estudios"
if project_path not in sys.path:
    sys.path.insert(0, project_path)

# app.py lee la clave desde FLASK_SECRET_KEY. Para evitar meter secretos en
# GitHub, se puede definir aquí la variable en el archivo WSGI privado del
# servidor (NO copiar una clave real al repo).
os.environ["FLASK_SECRET_KEY"] = "SUSTITUIR_EN_SERVIDOR_POR_SECRETO_ALEATORIO"

from app import app as application
```

**Atención:** la línea de ejemplo con `SUSTITUIR...` no es una clave segura. Hay que reemplazarla en el archivo WSGI privado del servidor. Mejor aún, configurar el secreto por el mecanismo de variables de entorno que proporcione el hosting. No cambiar el nombre `application`: PythonAnywhere busca ese objeto WSGI. Sin `FLASK_SECRET_KEY` definida en el servidor, cada recarga de la aplicación cerraría las sesiones abiertas: no dar por finalizado el despliegue público hasta configurarla.

5. En **Web**, comprobar que el virtualenv es correcto. En el apartado **Static files** se puede mapear `/static/` a `/home/TU_USUARIO/IS1-Planificador-de-Estudios/static/`, si el panel lo requiere; Flask sigue generando las rutas mediante `url_for('static', ...)`.
6. Pulsar **Reload** en la pestaña **Web**.
7. Abrir `https://TU_USUARIO.pythonanywhere.com/` desde un navegador diferente o un móvil.

Si aparece un error 500, consultar el **error log** desde la pestaña Web. Los fallos más comunes son una ruta mal escrita, entorno virtual equivocado, ausencia de dependencias, permisos de `todos.db` o imports incorrectos.

## 6. Qué ocurre con SQLite

La base de datos se crea automáticamente al importar `app.py` si la carpeta es escribible. En el proyecto actual su ruta se determina por `BASE_DIR / "todos.db"`, y `backend/db.py` resuelve la misma ubicación. No se debe cambiar a una ruta temporal o a memoria.

- **Persistencia:** los archivos de la cuenta gratuita de PythonAnywhere se conservan en su almacenamiento habitual, sujeto a las condiciones y cuotas del servicio. No supone una copia de seguridad automática.
- **Copias de seguridad:** hacerlas fuera del repositorio público y preferentemente usando el mecanismo de copia segura de SQLite (por ejemplo `sqlite3.Connection.backup`), evitando copiar directamente una base mientras se está escribiendo.
- **Concurrencia:** SQLite es apropiado para una demo pequeña; con muchos usuarios o escrituras simultáneas habrá que reevaluarlo.
- **Actualizaciones:** `git pull` actualiza el código, **no** debe sobrescribir `todos.db`. Revisar previamente las migraciones de `backend/db.py`.

## 7. Actualizar la app desde GitHub

Cuando haya cambios aprobados en `main`:

```bash
cd ~/IS1-Planificador-de-Estudios
git status
git pull --ff-only origin main
source ~/venvs/is1/bin/activate
python -m pip install -r requirements.txt
```

Luego abrir **Web** y pulsar **Reload**. No hacer `git reset --hard` ni comandos que puedan eliminar cambios o datos sin copia de seguridad. Ejecutar pruebas antes de actualizar la aplicación pública.

**No es despliegue automático:** en esta guía la sincronización es manual. GitHub por sí solo no reinicia la aplicación de PythonAnywhere.

## 8. Comprobaciones tras publicarla

- [ ] La URL pública abre el inicio.
- [ ] Carga correctamente CSS, imágenes y JavaScript.
- [ ] Permite registrarse con una cuenta de prueba.
- [ ] Permite cerrar sesión e iniciar sesión.
- [ ] Las tareas y asignaturas siguen disponibles después de recargar la página.
- [ ] Un usuario no puede leer ni modificar los datos privados de otro.
- [ ] Se puede ejecutar una planificación sin errores visibles.
- [ ] Las rutas de ajedrez/escudos fallan de forma controlada si la red externa está bloqueada.
- [ ] La web se visita por HTTPS y las cookies de sesión usan configuración apropiada.
- [ ] Se han hecho pruebas y existe una copia de seguridad restaurable.
- [ ] El equipo conoce la fecha de expiración/renovación del sitio gratuito.

**Limitación funcional ya documentada en el README:** las preferencias y partes de la vista previa del plan se guardan en `localStorage`, así que no se sincronizan entre diferentes navegadores o dispositivos, aunque se abra la misma web pública.

## 9. Diagnóstico y riesgos

| Síntoma | Causa probable | Qué comprobar |
|---|---|---|
| Error 500/502/504 | Fallo al importar Flask o WSGI | **Web > Error log**, ruta del proyecto, `from app import app as application` |
| `ModuleNotFoundError` | Entorno virtual incorrecto | Ruta de virtualenv y `pip install -r requirements.txt` |
| No aparece CSS/JS | Mapeo estático o ruta incorrecta | `/static/`, `static/`, panel Web |
| SQLite `unable to open database file` | Permisos o ruta de escritura | Carpeta del proyecto, permisos del usuario, cuota |
| `database is locked` | Escrituras simultáneas prolongadas | Cerrar conexiones, transacciones y revisar carga |
| Usuarios pierden su sesión | Clave de sesión variable o inválida | Mantener secreto estable en el servidor; no publicarlo |
| Ajedrez/escudos no cargan | Restricciones de Internet saliente | Lista de dominios permitidos de PythonAnywhere y fallback local |
| Web deja de estar disponible al mes | Caducidad del servicio gratuito | Renovarla en el panel o evaluar otro plan |
| Datos distintos entre móvil y PC | Uso de `localStorage` | Sincronización aún no implementada |

### Riesgos técnicos pendientes antes de una publicación real

1. **Seguridad:** la clave fija ya se sustituyó en el código por `FLASK_SECRET_KEY`. Antes de desplegar habría que configurar y custodiar una clave real por entorno y revisar autorización, validación de entradas y CSRF.
2. **Datos personales:** no trasladar una `todos.db` de pruebas con cuentas reales al repositorio ni a una demo pública; documentar quién administra los datos.
3. **Dependencia externa:** las APIs de ajedrez y fútbol podrían no ser accesibles en el plan gratuito; el ajedrez tiene reserva local, los escudos pueden devolver error.
4. **Cuotas:** CPU, disco y una única aplicación/worker; no está diseñado como infraestructura de producción a gran escala.
5. **Continuidad:** renovar la app gratuita cuando corresponda y conservar backups; no prometer disponibilidad permanente.

### Bibliografía y notas de alcance

- Características del plan gratis: https://help.pythonanywhere.com/pages/FreeAccountsFeatures
- Configuración de Flask existente por WSGI: https://help.pythonanywhere.com/pages/Flask/
- Guía general de apps web: https://help.pythonanywhere.com/pages/WebAppBasics/
- Precios y posibles cambios: https://www.pythonanywhere.com/pricing/

Esta guía describe **cómo** se publicaría la aplicación actual. No crea una cuenta de hosting, no realiza el despliegue, no cambia credenciales ni certifica que la app sea segura. El resultado final depende de aplicar las correcciones y verificar el servicio desplegado.
