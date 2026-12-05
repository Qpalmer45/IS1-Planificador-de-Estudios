"""API de asignaturas y temas (HU01, HU12, HU23, HU26)."""
from unicodedata import normalize

from flask import Blueprint, jsonify, request, session

from backend.db import get_db
from backend.utils import (
    COLORES_ASIGNATURA,
    NIVELES_DIFICULTAD,
    NIVELES_PRIORIDAD,
    login_required,
    validar_minutos_semanales,
)

asignaturas_bp = Blueprint("asignaturas", __name__)

LONGITUD_MAX_NOMBRE_ASIGNATURA = 100


def asignatura_to_dict(row):
    """Convierte una fila de asignaturas en un diccionario para la API (HU01, HU12)."""
    data = {
        "id": row["id"],
        "usuario_id": row["usuario_id"],
        "nombre": row["nombre"],
    }
    if "dificultad" in row.keys():
        data["dificultad"] = row["dificultad"]
    if "prioridad" in row.keys():
        data["prioridad"] = row["prioridad"]
    if "minutos_semanales" in row.keys():
        data["minutos_semanales"] = row["minutos_semanales"]
    if "color" in row.keys():
        data["color"] = row["color"]
    return data


def tema_to_dict(row):
    """Convierte una fila SQLite de tema al formato público de la API."""
    return {
        "id": row["id"],
        "usuario_id": row["usuario_id"],
        "asignatura_id": row["asignatura_id"],
        "titulo": row["titulo"],
        "contenido": row["contenido"],
        "estudiado": bool(row["estudiado"]),
    }


def validar_nombre_asignatura(valor, nombre_actual=None):
    """Recorta espacios y permite conservar un nombre anterior al límite."""
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError("El nombre de la asignatura no puede estar vacío.")
    nombre = valor.strip()
    if len(nombre) > LONGITUD_MAX_NOMBRE_ASIGNATURA and nombre != nombre_actual:
        raise ValueError(f"El nombre de la asignatura admite hasta {LONGITUD_MAX_NOMBRE_ASIGNATURA} caracteres.")
    return nombre


def clave_nombre_asignatura(nombre):
    """Compara nombres sin espacios exteriores, diferencias de caja ni de forma Unicode."""
    return normalize("NFC", nombre.strip()).casefold()


def validar_color_asignatura(valor):
    """Devuelve el color válido, '' para automático o None si el valor no es admitido."""
    if valor is None or valor == "":
        return ""
    return valor if valor in COLORES_ASIGNATURA else None


def buscar_asignatura_por_nombre(db, usuario_id, nombre):
    """Busca una asignatura existente del usuario por nombre normalizado."""
    clave = clave_nombre_asignatura(nombre)
    filas = db.execute("SELECT id, nombre FROM asignaturas WHERE usuario_id = ? ORDER BY id", (usuario_id,))
    for fila in filas:
        if clave_nombre_asignatura(fila["nombre"]) == clave:
            return fila["id"]
    return None


@asignaturas_bp.get("/api/asignaturas")
@login_required
def list_asignaturas():
    """Devuelve las asignaturas de la cuenta actual, de más nueva a más antigua (HU01, HU12)."""
    usuario_id = session["usuario_id"]
    rows = get_db().execute(
        """SELECT id, usuario_id, nombre, dificultad, prioridad, minutos_semanales, color
           FROM asignaturas
           WHERE usuario_id = ?
           ORDER BY id DESC""",
        (usuario_id,),
    ).fetchall()
    return jsonify([asignatura_to_dict(row) for row in rows]), 200


@asignaturas_bp.post("/api/asignaturas")
@login_required
def create_asignatura():
    """Crea una asignatura para el usuario autenticado (HU01, HU12)."""
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Debes enviar un objeto JSON con el nombre de la asignatura."}), 400

    try:
        nombre = validar_nombre_asignatura(data.get("nombre"))
    except ValueError as exc:
        return jsonify(error=str(exc)), 400

    dificultad = "media"
    if "dificultad" in data:
        dif_val = data["dificultad"]
        if not isinstance(dif_val, str) or dif_val.strip().lower() not in NIVELES_DIFICULTAD:
            return jsonify({"error": "La dificultad debe ser baja, media o alta."}), 400
        dificultad = dif_val.strip().lower()

    prioridad = "media"
    if "prioridad" in data:
        prio_val = data["prioridad"]
        if not isinstance(prio_val, str) or prio_val.strip().lower() not in NIVELES_PRIORIDAD:
            return jsonify({"error": "La prioridad debe ser baja, media o alta."}), 400
        prioridad = prio_val.strip().lower()

    try:
        minutos_semana = validar_minutos_semanales(data.get("minutos_semanales", 0))
    except ValueError as exc:
        return jsonify(error=str(exc)), 400

    color = validar_color_asignatura(data.get("color"))
    if color is None:
        return jsonify({"error": "El color debe ser uno de los predefinidos."}), 400

    usuario_id = session["usuario_id"]
    db = get_db()
    with db:
        db.execute("BEGIN IMMEDIATE")
        if buscar_asignatura_por_nombre(db, usuario_id, nombre) is not None:
            return jsonify(error="Ya tienes una asignatura con ese nombre."), 409
        cursor = db.execute(
            "INSERT INTO asignaturas (usuario_id, nombre, dificultad, prioridad, minutos_semanales, color) VALUES (?, ?, ?, ?, ?, ?)",
            (usuario_id, nombre, dificultad, prioridad, minutos_semana, color),
        )
        row = db.execute(
            "SELECT id, usuario_id, nombre, dificultad, prioridad, minutos_semanales, color FROM asignaturas WHERE id = ? AND usuario_id = ?",
            (cursor.lastrowid, usuario_id),
        ).fetchone()
    return jsonify(asignatura_to_dict(row)), 201


@asignaturas_bp.get("/api/asignaturas/<int:asignatura_id>")
@login_required
def get_asignatura(asignatura_id):
    """Devuelve el contenido base del apartado de una asignatura propia (HU23, HU12)."""
    row = get_db().execute(
        """SELECT id, usuario_id, nombre, dificultad, prioridad, minutos_semanales, color
           FROM asignaturas
           WHERE id = ? AND usuario_id = ?""",
        (asignatura_id, session["usuario_id"]),
    ).fetchone()
    if row is None:
        return jsonify({"error": "Asignatura no encontrada."}), 404
    return jsonify(asignatura_to_dict(row)), 200


@asignaturas_bp.patch("/api/asignaturas/<int:asignatura_id>")
@login_required
def update_asignatura(asignatura_id):
    """Cambia el nombre y/o atributos HU12 de una asignatura propia (HU01, HU12)."""
    usuario_id = session["usuario_id"]
    db = get_db()
    db.execute("BEGIN IMMEDIATE")
    existing = db.execute(
        "SELECT id, nombre FROM asignaturas WHERE id = ? AND usuario_id = ?",
        (asignatura_id, usuario_id),
    ).fetchone()
    if existing is None:
        return jsonify({"error": "Asignatura no encontrada."}), 404

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Debes enviar un objeto JSON con el nombre de la asignatura."}), 400

    updates = []
    params = []

    if "nombre" in data:
        try:
            nombre = validar_nombre_asignatura(data["nombre"], existing["nombre"])
        except ValueError as exc:
            return jsonify(error=str(exc)), 400
        cambia_nombre = clave_nombre_asignatura(nombre) != clave_nombre_asignatura(existing["nombre"])
        if cambia_nombre and buscar_asignatura_por_nombre(db, usuario_id, nombre) is not None:
            return jsonify(error="Ya tienes una asignatura con ese nombre."), 409
        updates.append("nombre = ?")
        params.append(nombre)

    if "dificultad" in data:
        dif_val = data["dificultad"]
        if not isinstance(dif_val, str) or dif_val.strip().lower() not in NIVELES_DIFICULTAD:
            return jsonify({"error": "La dificultad debe ser baja, media o alta."}), 400
        updates.append("dificultad = ?")
        params.append(dif_val.strip().lower())

    if "prioridad" in data:
        prio_val = data["prioridad"]
        if not isinstance(prio_val, str) or prio_val.strip().lower() not in NIVELES_PRIORIDAD:
            return jsonify({"error": "La prioridad debe ser baja, media o alta."}), 400
        updates.append("prioridad = ?")
        params.append(prio_val.strip().lower())

    if "minutos_semanales" in data:
        try:
            minutos_semana = validar_minutos_semanales(data["minutos_semanales"])
        except ValueError as exc:
            return jsonify(error=str(exc)), 400
        updates.append("minutos_semanales = ?")
        params.append(minutos_semana)

    if "color" in data:
        color = validar_color_asignatura(data["color"])
        if color is None:
            return jsonify({"error": "El color debe ser uno de los predefinidos."}), 400
        updates.append("color = ?")
        params.append(color)

    if not updates:
        return jsonify({"error": "Debes enviar al menos un campo para actualizar."}), 400

    with db:
        db.execute(
            f"UPDATE asignaturas SET {', '.join(updates)} WHERE id = ? AND usuario_id = ?",
            (*params, asignatura_id, usuario_id),
        )
        row = db.execute(
            "SELECT id, usuario_id, nombre, dificultad, prioridad, minutos_semanales, color FROM asignaturas WHERE id = ? AND usuario_id = ?",
            (asignatura_id, usuario_id),
        ).fetchone()
    return jsonify(asignatura_to_dict(row)), 200


@asignaturas_bp.delete("/api/asignaturas/<int:asignatura_id>")
@login_required
def delete_asignatura(asignatura_id):
    """Elimina una asignatura y conserva tareas y entregas sin materia."""
    db = get_db()
    usuario_id = session["usuario_id"]
    with db:
        db.execute("BEGIN IMMEDIATE")
        asignatura = db.execute(
            "SELECT id FROM asignaturas WHERE id = ? AND usuario_id = ?",
            (asignatura_id, usuario_id),
        ).fetchone()
        if asignatura is None:
            return jsonify({"error": "Asignatura no encontrada."}), 404

        dependencia_ajena = db.execute(
            """SELECT 1 FROM (
                   SELECT usuario_id FROM tareas_planificadas WHERE asignatura_id = ?
                   UNION ALL
                   SELECT usuario_id FROM temas WHERE asignatura_id = ?
                   UNION ALL
                   SELECT usuario_id FROM horarios_clases WHERE asignatura_id = ?
               ) WHERE usuario_id != ? LIMIT 1""",
            (asignatura_id, asignatura_id, asignatura_id, usuario_id),
        ).fetchone()
        if dependencia_ajena is not None:
            return jsonify({
                "error": "No se puede eliminar la asignatura porque tiene datos asociados a otra cuenta."
            }), 409

        examen = db.execute(
            """SELECT 1 FROM tareas_planificadas
               WHERE asignatura_id = ? AND usuario_id = ? AND tipo = 'examen'
               LIMIT 1""",
            (asignatura_id, usuario_id),
        ).fetchone()
        if examen is not None:
            return jsonify({
                "error": "No se puede eliminar la asignatura mientras tenga exámenes asociados. Reasígnalos o elimínalos primero."
            }), 409

        db.execute(
            """UPDATE tareas_planificadas SET asignatura_id = NULL
               WHERE asignatura_id = ? AND usuario_id = ?
               AND tipo IN ('tarea', 'entrega')""",
            (asignatura_id, usuario_id),
        )
        db.execute(
            "DELETE FROM asignaturas WHERE id = ? AND usuario_id = ?",
            (asignatura_id, usuario_id),
        )
    return jsonify({"mensaje": "Asignatura eliminada con éxito."}), 200


@asignaturas_bp.get("/api/asignaturas/<int:asignatura_id>/temas")
@login_required
def list_temas(asignatura_id):
    """Lista los temas de una asignatura propia, con filtro de estado opcional."""
    usuario_id = session["usuario_id"]
    db = get_db()
    asignatura = db.execute(
        "SELECT id FROM asignaturas WHERE id = ? AND usuario_id = ?",
        (asignatura_id, usuario_id),
    ).fetchone()
    if asignatura is None:
        return jsonify({"error": "Asignatura no encontrada."}), 404

    estado = request.args.get("estado")
    if estado not in (None, "pendiente", "estudiado"):
        return jsonify({"error": "El estado debe ser pendiente o estudiado."}), 400

    query = """SELECT id, usuario_id, asignatura_id, titulo, contenido, estudiado
               FROM temas
               WHERE asignatura_id = ? AND usuario_id = ?"""
    params = [asignatura_id, usuario_id]
    if estado is not None:
        query += " AND estudiado = ?"
        params.append(1 if estado == "estudiado" else 0)
    query += " ORDER BY id"
    rows = db.execute(query, params).fetchall()
    return jsonify([tema_to_dict(row) for row in rows]), 200


@asignaturas_bp.post("/api/asignaturas/<int:asignatura_id>/temas")
@login_required
def create_tema(asignatura_id):
    """Crea un tema pendiente en una asignatura propia."""
    usuario_id = session["usuario_id"]
    db = get_db()
    asignatura = db.execute(
        "SELECT id FROM asignaturas WHERE id = ? AND usuario_id = ?",
        (asignatura_id, usuario_id),
    ).fetchone()
    if asignatura is None:
        return jsonify({"error": "Asignatura no encontrada."}), 404

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Debes enviar un objeto JSON con título y contenido."}), 400

    titulo = data.get("titulo")
    contenido = data.get("contenido", "")
    if not isinstance(titulo, str) or not titulo.strip():
        return jsonify({"error": "El título del tema no puede estar vacío."}), 400
    if not isinstance(contenido, str):
        return jsonify({"error": "El contenido del tema debe ser texto."}), 400

    with db:
        cursor = db.execute(
            """INSERT INTO temas
               (usuario_id, asignatura_id, titulo, contenido)
               VALUES (?, ?, ?, ?)""",
            (usuario_id, asignatura_id, titulo.strip(), contenido),
        )
        row = db.execute(
            """SELECT id, usuario_id, asignatura_id, titulo, contenido, estudiado
               FROM temas WHERE id = ? AND usuario_id = ?""",
            (cursor.lastrowid, usuario_id),
        ).fetchone()
    return jsonify(tema_to_dict(row)), 201


@asignaturas_bp.patch("/api/temas/<int:tema_id>")
@login_required
def update_tema(tema_id):
    """Actualiza uno o varios campos de un tema propio."""
    usuario_id = session["usuario_id"]
    db = get_db()
    existing = db.execute(
        "SELECT id FROM temas WHERE id = ? AND usuario_id = ?",
        (tema_id, usuario_id),
    ).fetchone()
    if existing is None:
        return jsonify({"error": "Tema no encontrado."}), 404

    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data:
        return jsonify({"error": "Debes enviar los campos que quieres actualizar."}), 400

    allowed_fields = {"titulo", "contenido", "estudiado"}
    if not set(data).issubset(allowed_fields):
        return jsonify({"error": "El tema contiene campos no permitidos."}), 400

    updates = {}
    if "titulo" in data:
        titulo = data["titulo"]
        if not isinstance(titulo, str) or not titulo.strip():
            return jsonify({"error": "El título del tema no puede estar vacío."}), 400
        updates["titulo"] = titulo.strip()
    if "contenido" in data:
        contenido = data["contenido"]
        if not isinstance(contenido, str):
            return jsonify({"error": "El contenido del tema debe ser texto."}), 400
        updates["contenido"] = contenido
    if "estudiado" in data:
        estudiado = data["estudiado"]
        if type(estudiado) is not bool:
            return jsonify({"error": "El estado estudiado debe ser booleano."}), 400
        updates["estudiado"] = int(estudiado)

    assignments = ", ".join(f"{field} = ?" for field in updates)
    with db:
        db.execute(
            f"UPDATE temas SET {assignments} WHERE id = ? AND usuario_id = ?",
            (*updates.values(), tema_id, usuario_id),
        )
        row = db.execute(
            """SELECT id, usuario_id, asignatura_id, titulo, contenido, estudiado
               FROM temas WHERE id = ? AND usuario_id = ?""",
            (tema_id, usuario_id),
        ).fetchone()
    return jsonify(tema_to_dict(row)), 200


@asignaturas_bp.delete("/api/temas/<int:tema_id>")
@login_required
def delete_tema(tema_id):
    """Elimina únicamente el tema perteneciente al usuario actual."""
    db = get_db()
    with db:
        cursor = db.execute(
            "DELETE FROM temas WHERE id = ? AND usuario_id = ?",
            (tema_id, session["usuario_id"]),
        )
    if cursor.rowcount == 0:
        return jsonify({"error": "Tema no encontrado."}), 404
    return jsonify({"mensaje": "Tema eliminado con éxito."}), 200
