"""API de To-Dos rápidos (HU27, HU12)."""
from flask import Blueprint, jsonify, request, session

from backend.db import get_db
from backend.utils import NIVELES_PRIORIDAD, login_required

todos_bp = Blueprint("todos", __name__)


def todo_to_dict(row):
    """Convierte una fila de la tabla todos a un diccionario serializable (HU27, HU12)."""
    data = {
        "id": row["id"],
        "usuario_id": row["usuario_id"],
        "titulo": row["titulo"],
        "completada": bool(row["completada"]),
    }
    if "prioridad" in row.keys():
        data["prioridad"] = row["prioridad"]
    if "fecha_creacion" in row.keys():
        data["fecha_creacion"] = row["fecha_creacion"]
    else:
        data["fecha_creacion"] = None
    return data


@todos_bp.get("/api/todos")
@login_required
def list_todos():
    """Devuelve todas las notas rápidas del usuario autenticado (HU27, HU12)."""
    usuario_id = session["usuario_id"]
    db = get_db()
    rows = db.execute(
        "SELECT id, usuario_id, titulo, completada, prioridad, fecha_creacion FROM todos WHERE usuario_id = ? ORDER BY id DESC",
        (usuario_id,),
    ).fetchall()
    return jsonify([todo_to_dict(row) for row in rows])


@todos_bp.post("/api/todos")
@login_required
def create_todo():
    """Crea una nueva nota rápida para el usuario autenticado (HU27, HU12)."""
    data = request.get_json(silent=True) or {}
    titulo = data.get("titulo", "")
    if not isinstance(titulo, str):
        return jsonify({"error": "La tarea debe tener entre 1 y 200 caracteres."}), 400
    titulo = titulo.strip()
    if not titulo or len(titulo) > 200:
        return jsonify({"error": "La tarea debe tener entre 1 y 200 caracteres."}), 400

    prioridad = "media"
    if "prioridad" in data:
        prio_val = data["prioridad"]
        if not isinstance(prio_val, str) or prio_val.strip().lower() not in NIVELES_PRIORIDAD:
            return jsonify({"error": "La prioridad debe ser baja, media o alta."}), 400
        prioridad = prio_val.strip().lower()

    usuario_id = session["usuario_id"]
    db = get_db()
    with db:
        cursor = db.execute(
            "INSERT INTO todos (usuario_id, titulo, prioridad) VALUES (?, ?, ?)",
            (usuario_id, titulo, prioridad),
        )
        row = db.execute(
            "SELECT id, usuario_id, titulo, completada, prioridad, fecha_creacion FROM todos WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()
    return jsonify(todo_to_dict(row)), 201


@todos_bp.patch("/api/todos/<int:todo_id>")
@login_required
def update_todo(todo_id):
    """Actualiza una nota rápida existente: título, completada y/o prioridad (HU27, HU12)."""
    usuario_id = session["usuario_id"]
    data = request.get_json(silent=True) or {}
    updates, params = [], []

    db = get_db()
    existing = db.execute(
        "SELECT id FROM todos WHERE id = ? AND usuario_id = ?", (todo_id, usuario_id)
    ).fetchone()

    if existing is None:
        return jsonify({"error": "Tarea no encontrada o no pertenece a tu usuario."}), 404

    if "titulo" in data:
        titulo = data["titulo"]
        if not isinstance(titulo, str):
            return jsonify({"error": "El título debe tener entre 1 y 200 caracteres."}), 400
        titulo = titulo.strip()
        if not titulo or len(titulo) > 200:
            return jsonify({"error": "El título debe tener entre 1 y 200 caracteres."}), 400
        updates.append("titulo = ?")
        params.append(titulo)

    if "completada" in data:
        if type(data["completada"]) is not bool:
            return jsonify({"error": "El estado completada debe ser booleano."}), 400
        updates.append("completada = ?")
        params.append(int(data["completada"]))

    if "prioridad" in data:
        prio_val = data["prioridad"]
        if not isinstance(prio_val, str) or prio_val.strip().lower() not in NIVELES_PRIORIDAD:
            return jsonify({"error": "La prioridad debe ser baja, media o alta."}), 400
        updates.append("prioridad = ?")
        params.append(prio_val.strip().lower())

    if not updates:
        return jsonify({"error": "No se enviaron campos válidos para actualizar."}), 400

    with db:
        db.execute(
            f"UPDATE todos SET {', '.join(updates)} WHERE id = ? AND usuario_id = ?",
            (*params, todo_id, usuario_id),
        )
        row = db.execute(
            "SELECT id, usuario_id, titulo, completada, prioridad, fecha_creacion FROM todos WHERE id = ?",
            (todo_id,),
        ).fetchone()
    return jsonify(todo_to_dict(row))


@todos_bp.delete("/api/todos/<int:todo_id>")
@login_required
def delete_todo(todo_id):
    """Elimina una nota rápida del usuario autenticado (HU27)."""
    usuario_id = session["usuario_id"]
    db = get_db()
    with db:
        cursor = db.execute(
            "DELETE FROM todos WHERE id = ? AND usuario_id = ?", (todo_id, usuario_id)
        )
    if cursor.rowcount == 0:
        return jsonify({"error": "Tarea no encontrada o no pertenece a tu usuario."}), 404
    return jsonify({"mensaje": "Tarea eliminada con éxito."}), 200
