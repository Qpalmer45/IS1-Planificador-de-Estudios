"""Aplicación web IS1: Planificador de Estudios.

Punto de entrada de la aplicación Flask: configura las sesiones, registra los
blueprints de cada dominio y expone los símbolos compartidos del backend.
"""
import os
import secrets
from pathlib import Path

from flask import Flask, g
from werkzeug.security import check_password_hash, generate_password_hash

from backend.asignaturas import asignatura_to_dict, asignaturas_bp, tema_to_dict
from backend.auth import auth_bp
from backend.db import close_db, get_db, initialize_database, preparar_tabla_actividades
from backend.horarios import (
    horarios_bp,
    is_time_slot_available,
    obtener_intervalos_ocupados,
)
from backend.juegos import (
    _chess_cache,
    _chess_daily_set,
    _chess_fetch_json,
    _club_cache,
    _sudoku_daily,
    juegos_bp,
)
from backend.planificacion import obtener_datos_planificacion, planificacion_bp
from backend.recordatorios import recordatorios_bp
from backend.tareas import tareas_bp, validar_tarea
from backend.todos import todo_to_dict, todos_bp
from backend.utils import ZONA_PLANIFICADOR, hoy_planificador, login_required

BASE_DIR = Path(__file__).resolve().parent
DATABASE = Path(
    os.environ.get("PLANIFICADOR_DATABASE", str(BASE_DIR / "todos.db"))
)

app = Flask(__name__)
# La clave de sesión se lee del entorno (RTF: G4 L-04 y G5 n.º 7). Si no está
# definida, se genera una aleatoria por proceso: el arranque local funciona sin
# configuración, pero las sesiones no sobreviven a un reinicio del servidor.
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

app.teardown_appcontext(close_db)

for blueprint in (
    auth_bp,
    todos_bp,
    asignaturas_bp,
    tareas_bp,
    planificacion_bp,
    horarios_bp,
    recordatorios_bp,
    juegos_bp,
):
    app.register_blueprint(blueprint)

# Prepara o actualiza el esquema al importar el módulo, antes de atender rutas.
initialize_database()

__all__ = [
    "BASE_DIR",
    "DATABASE",
    "ZONA_PLANIFICADOR",
    "_chess_cache",
    "_chess_daily_set",
    "_chess_fetch_json",
    "_club_cache",
    "_sudoku_daily",
    "app",
    "asignatura_to_dict",
    "check_password_hash",
    "close_db",
    "g",
    "generate_password_hash",
    "get_db",
    "hoy_planificador",
    "initialize_database",
    "is_time_slot_available",
    "login_required",
    "obtener_datos_planificacion",
    "obtener_intervalos_ocupados",
    "preparar_tabla_actividades",
    "tema_to_dict",
    "todo_to_dict",
    "validar_tarea",
]

if __name__ == "__main__":
    # Permite ejecutar este módulo directamente para desarrollo local.
    # La depuración queda desactivada salvo que se pida con FLASK_DEBUG=1
    # (RTF: G4 L-04 y G5 n.º 9).
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
