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

