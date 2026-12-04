# Despliegue gratuito del Planificador de Estudios (IS1)

**Fecha de revisión:** 4 de diciembre de 2026  
**Estado:** guía de despliegue; NO significa que la aplicación esté ya publicada.  
**Repositorio:** https://github.com/Qpalmer45/IS1-Planificador-de-Estudios  
**Rama:** `main`.

## 1. Objetivo y solución elegida

Queremos pasar de `http://127.0.0.1:5000` (solo accesible en el propio ordenador) a una URL pública que se pueda abrir desde cualquier dispositivo, sin mantener nuestro PC encendido.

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
- El bloque `if __name__ == "__main__": app.run(debug=True)` es para desarrollo local y **no** debe ser el proceso público. PythonAnywhere usará WSGI.
- El sistema tiene rutas que consultan servicios externos para puzzles de ajedrez y escudos de equipos. Las restricciones de salida a Internet del plan gratuito pueden impedir esas consultas.

No se necesita React, Node.js ni despliegue separado del frontend para servir las páginas existentes. La opción propuesta pretende reutilizar la aplicación actual y su SQLite.

## 3. Preparación antes de publicar

**No publicar datos reales sin corregir la seguridad.** En el `app.py` actual la clave de firma de sesión está escrita en el repositorio. Antes de registrar usuarios reales, sustituir:

```python
app.secret_key = "clave_secreta_is1_planificador_estudios_segura"
```

por:

```python
import os
app.secret_key = os.environ["FLASK_SECRET_KEY"]
```

Esto requiere configurar `FLASK_SECRET_KEY` en el servidor, con una clave aleatoria larga, y también en cualquier entorno local que utilice el código modificado. Una forma de generarla desde una consola Python es:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

No subir nunca esa clave a GitHub, a capturas o a la documentación. Mantener `SESSION_COOKIE_HTTPONLY=True` y `SESSION_COOKIE_SAMESITE="Lax"`; al servir exclusivamente por HTTPS, configurar también `SESSION_COOKIE_SECURE=True`. Comprobar protección CSRF para operaciones autenticadas y revisar permisos de los endpoints antes de exponerlos a internet.

**Datos:** la base `todos.db` del servidor será distinta de la local. La inicialización actual crea las tablas si no existen; no subir una base de desarrollo con información personal. Guardar copias de seguridad privadas de SQLite, especialmente antes de migrar o actualizar el esquema.

**Pruebas previas** (desde la raíz en un entorno con dependencias instaladas):

```bash
python -m unittest discover -s tests -p "test_*.py" -v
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

