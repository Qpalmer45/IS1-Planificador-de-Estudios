"""Rutas de navegación HTML y API de autenticación (HU20, HU21)."""
import re
import sqlite3

from flask import Blueprint, jsonify, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from backend.db import get_db
from backend.utils import ZONA_PLANIFICADOR

auth_bp = Blueprint("auth", __name__)

EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@auth_bp.get("/")
def home():
    """Pantalla principal (Dashboard y pestañas). Requiere autenticación."""
    # Comprueba la sesión antes de renderizar el panel con datos del usuario.
    if "usuario_id" not in session:
        return redirect(url_for("auth.login_view"))
    # Los valores por defecto permiten renderizar la plantilla incluso si la
    # sesión antigua no contiene todavía nombre o correo.
    return render_template(
        "index.html",
        zona_planificador=ZONA_PLANIFICADOR.key,
        usuario_nombre=session.get("nombre", "Estudiante"),
        usuario_email=session.get("email", ""),
    )


@auth_bp.get("/login")
def login_view():
    """Vista de inicio de sesión (HU21). Si ya está autenticado, va al inicio."""
    if "usuario_id" in session:
        return redirect(url_for("auth.home"))
    return render_template("login.html")


@auth_bp.get("/registro")
def registro_view():
    """Vista de registro (HU20). Si ya está autenticado, va al inicio."""
    if "usuario_id" in session:
        return redirect(url_for("auth.home"))
    return render_template("registro.html")


@auth_bp.post("/api/registro")
def registrar_usuario():
    """Registra una nueva cuenta de estudiante (HU20)."""
    data = request.get_json(silent=True) or {}
    nombre = data.get("nombre", "").strip()
    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    if not email or not EMAIL_REGEX.match(email):
        return jsonify({"error": "Debes introducir un correo electrónico válido."}), 400

    if not isinstance(password, str) or not password.strip():
        return jsonify({"error": "La contraseña debe tener al menos 6 caracteres."}), 400

    if not nombre:
        nombre = email.split("@")[0].capitalize()
    elif len(nombre) > 100:
        return jsonify({"error": "El nombre no puede exceder los 100 caracteres."}), 400

    if len(password) < 6:
        return jsonify({"error": "La contraseña debe tener al menos 6 caracteres."}), 400

    password_hash = generate_password_hash(password)
    db = get_db()

    try:
        with db:
            cursor = db.execute(
                "INSERT INTO usuarios (nombre, email, password_hash) VALUES (?, ?, ?)",
                (nombre, email, password_hash),
            )
            usuario_id = cursor.lastrowid

        session["usuario_id"] = usuario_id
        session["email"] = email
        session["nombre"] = nombre

        return jsonify({
            "mensaje": "Cuenta creada con éxito.",
            "usuario": {"id": usuario_id, "nombre": nombre, "email": email},
        }), 201
    except sqlite3.IntegrityError:
        return jsonify({"error": "Este correo electrónico ya está registrado. Prueba a iniciar sesión."}), 409


@auth_bp.post("/api/login")
def iniciar_sesion():
    """Inicia sesión con credenciales válidas (HU21)."""
    data = request.get_json(silent=True) or {}
    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    if not email or not isinstance(password, str) or not password:
        return jsonify({"error": "Por favor, introduce tu correo y contraseña."}), 400

    db = get_db()
    user = db.execute(
        "SELECT * FROM usuarios WHERE email = ?", (email,)
    ).fetchone()

    if user is None or not check_password_hash(user["password_hash"], password):
        return jsonify({"error": "El correo electrónico o la contraseña son incorrectos."}), 401

    nombre = user["nombre"] if user["nombre"] else user["email"].split("@")[0].capitalize()

    session["usuario_id"] = user["id"]
    session["email"] = user["email"]
    session["nombre"] = nombre

    return jsonify({
        "mensaje": "Inicio de sesión correcto.",
        "usuario": {"id": user["id"], "nombre": nombre, "email": user["email"]},
    }), 200


@auth_bp.post("/api/logout")
def cerrar_sesion():
    """Cierra la sesión del usuario actual."""
    session.clear()
    return jsonify({"mensaje": "Sesión cerrada correctamente."}), 200


@auth_bp.get("/api/usuario_actual")
def usuario_actual():
    """Devuelve la información del usuario autenticado."""
    if "usuario_id" in session:
        return jsonify({
            "autenticado": True,
            "id": session["usuario_id"],
            "nombre": session.get("nombre", "Estudiante"),
            "email": session.get("email", ""),
        }), 200
    return jsonify({"autenticado": False}), 200
