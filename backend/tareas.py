"""API de tareas, entregas y exámenes planificables (HU04)."""
from datetime import date

from flask import Blueprint, jsonify, request, session

from backend.db import get_db
from backend.utils import login_required, obtener_fecha_hoy, validar_minutos_semanales

tareas_bp = Blueprint("tareas", __name__)

CAMPOS_TAREA = ("titulo", "tipo", "fecha_limite", "minutos_estimados")


def validar_tarea(datos, parcial=False, fecha_anterior=None):
    """Valida y normaliza los campos editables antes de escribir en SQLite."""
    if not isinstance(datos, dict) or not datos:
        raise ValueError("Envía los datos de la tarea o entrega.")
    if datos.keys() - (set(CAMPOS_TAREA) | {"minutos_semanales", "asignatura_id"}):
        raise ValueError("La petición incluye campos que no se pueden modificar.")
    if not parcial and not all(campo in datos for campo in CAMPOS_TAREA):
        raise ValueError("Indica el título, el tipo, la fecha límite y el tiempo estimado.")

    campos = datos.copy()
    if "minutos_semanales" in campos:
        campos["minutos_semanales"] = validar_minutos_semanales(campos["minutos_semanales"])
    if "asignatura_id" in campos and campos["asignatura_id"] is not None and (
        type(campos["asignatura_id"]) is not int or campos["asignatura_id"] <= 0
    ):
        raise ValueError("Selecciona una asignatura válida.")
    if campos.get("tipo") == "examen":
        if campos.get("asignatura_id") is None:
            raise ValueError("El examen debe estar asociado a una asignatura.")
        if campos.get("minutos_semanales", 0) != 0:
            raise ValueError("Los exámenes utilizan las horas de su asignatura.")
        campos["minutos_semanales"] = 0
    if "titulo" in campos:
        titulo = campos["titulo"]
        if not isinstance(titulo, str) or not 1 <= len(titulo.strip()) <= 200:
            raise ValueError("El título debe tener entre 1 y 200 caracteres.")
        campos["titulo"] = titulo.strip()
    if "tipo" in campos and campos["tipo"] not in ("tarea", "entrega", "examen"):
        raise ValueError("Elige tarea, entrega o examen.")
    if "fecha_limite" in campos:
        fecha = campos["fecha_limite"]
        try:
            if not isinstance(fecha, str) or date.fromisoformat(fecha).isoformat() != fecha:
                raise ValueError
        except ValueError:
            raise ValueError("Indica una fecha límite válida en formato AAAA-MM-DD.") from None
        if fecha != fecha_anterior and fecha < obtener_fecha_hoy().isoformat():
            raise ValueError("La fecha debe ser hoy o posterior.")
    if "minutos_estimados" in campos:
        minutos_est = campos["minutos_estimados"]
        if type(minutos_est) is not int or not 1 <= minutos_est <= 2**53 - 1:
            raise ValueError("El tiempo estimado debe ser un número entero positivo de minutos.")
    return campos


def listar_tareas_planificadas(usuario_id):
    """Devuelve las tareas, entregas y exámenes del usuario ordenadas por fecha límite."""
    filas = get_db().execute(
        """SELECT id, titulo, tipo, fecha_limite, minutos_estimados, minutos_semanales, asignatura_id
           FROM tareas_planificadas WHERE usuario_id = ? ORDER BY fecha_limite, id""",
        (usuario_id,),
    )
    return [dict(fila) for fila in filas]


@tareas_bp.get("/api/tareas")
@login_required
def listar_tareas():
    """Lista las actividades planificables del usuario autenticado (HU04)."""
    return jsonify(listar_tareas_planificadas(session["usuario_id"]))


@tareas_bp.post("/api/tareas")
@login_required
def crear_tarea():
    """Crea una tarea, entrega o examen para el usuario autenticado (HU04)."""
    try:
        campos = validar_tarea(request.get_json(silent=True))
    except ValueError as error:
        return jsonify(error=str(error)), 400

    campos.setdefault("minutos_semanales", 0)
    campos.setdefault("asignatura_id", None)
    db = get_db()
    if campos["asignatura_id"] is not None and db.execute(
        "SELECT 1 FROM asignaturas WHERE id = ? AND usuario_id = ?",
        (campos["asignatura_id"], session["usuario_id"]),
    ).fetchone() is None:
        return jsonify(error="Asignatura no encontrada."), 400
    with db:
        cursor = db.execute(
            """INSERT INTO tareas_planificadas
               (usuario_id, titulo, tipo, fecha_limite, minutos_estimados, minutos_semanales, asignatura_id)
               VALUES (:usuario_id, :titulo, :tipo, :fecha_limite, :minutos_estimados, :minutos_semanales, :asignatura_id)""",
            {**campos, "usuario_id": session["usuario_id"]},
        )
    return jsonify(id=cursor.lastrowid, **campos), 201


@tareas_bp.patch("/api/tareas/<int:tarea_id>")
@login_required
def editar_tarea(tarea_id):
    """Actualiza parcialmente una actividad propia; los exámenes no admiten minutos propios."""
    db = get_db()
    identidad = {"id": str(tarea_id), "usuario_id": session["usuario_id"]}
    with db:
        db.execute("BEGIN IMMEDIATE")
        original = db.execute(
            "SELECT fecha_limite, tipo, asignatura_id FROM tareas_planificadas WHERE id = :id AND usuario_id = :usuario_id",
            identidad,
        ).fetchone()
        if original is None:
            return jsonify(error="Actividad no encontrada."), 404
        try:
            cambios = validar_tarea(
                request.get_json(silent=True),
                parcial=True,
                fecha_anterior=original["fecha_limite"],
            )
        except ValueError as error:
            return jsonify(error=str(error)), 400
        tipo_final = cambios.get("tipo", original["tipo"])
        asignatura_final = cambios.get("asignatura_id", original["asignatura_id"])
        if tipo_final == "examen":
            if asignatura_final is None:
                return jsonify(error="El examen debe tener asignatura."), 400
            if cambios.get("minutos_semanales", 0) != 0:
                return jsonify(error="Los exámenes utilizan las horas de su asignatura."), 400
            cambios["minutos_semanales"] = 0
        if asignatura_final is not None and db.execute(
            "SELECT 1 FROM asignaturas WHERE id = ? AND usuario_id = ?",
            (asignatura_final, session["usuario_id"]),
        ).fetchone() is None:
            return jsonify(error="Asignatura no encontrada."), 400
        asignaciones = ", ".join(
            f"{campo} = :{campo}"
            for campo in (*CAMPOS_TAREA, "minutos_semanales", "asignatura_id")
            if campo in cambios
        )
        db.execute(
            f"""UPDATE tareas_planificadas SET {asignaciones}
                WHERE id = :id AND usuario_id = :usuario_id""",
            {**identidad, **cambios},
        )
        fila = db.execute(
            """SELECT id, titulo, tipo, fecha_limite, minutos_estimados, minutos_semanales, asignatura_id
               FROM tareas_planificadas WHERE id = :id AND usuario_id = :usuario_id""",
            identidad,
        ).fetchone()
    return jsonify(dict(fila))


@tareas_bp.delete("/api/tareas/<int:tarea_id>")
@login_required
def eliminar_tarea(tarea_id):
    """Elimina una actividad planificada que pertenezca al usuario actual."""
    db = get_db()
    with db:
        cursor = db.execute(
            "DELETE FROM tareas_planificadas WHERE id = ? AND usuario_id = ?",
            (str(tarea_id), session["usuario_id"]),
        )
    if not cursor.rowcount:
        return jsonify(error="Tarea o entrega no encontrada."), 404
    return "", 204
