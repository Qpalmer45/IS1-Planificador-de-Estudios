"""API de preferencias de aprendizaje y generación de vista previa semanal (HU16, HU06, HU42)."""
from datetime import date, timedelta

from flask import Blueprint, jsonify, request, session

from backend.asignaturas import asignatura_to_dict
from backend.db import get_db
from backend.tareas import listar_tareas_planificadas
from backend.todos import todo_to_dict
from backend.utils import FRANJAS_CONCENTRACION_VALIDAS, login_required, obtener_fecha_hoy
from planificador import generar_semana

planificacion_bp = Blueprint("planificacion", __name__)


@planificacion_bp.get("/api/preferencias-estudio")
@login_required
def obtener_preferencias_estudio():
    """Devuelve las preferencias de aprendizaje del usuario autenticado (HU16)."""
    usuario_id = session["usuario_id"]
    db = get_db()
    fila = db.execute(
        "SELECT duracion_sesion_preferida, franja_concentracion "
        "FROM preferencias_estudio WHERE usuario_id = ?",
        (usuario_id,),
    ).fetchone()
    if fila is None:
        return jsonify({
            "duracion_sesion_preferida": 60,
            "franja_concentracion": "sin_preferencia",
        }), 200
    return jsonify({
        "duracion_sesion_preferida": fila["duracion_sesion_preferida"],
        "franja_concentracion": fila["franja_concentracion"],
    }), 200


@planificacion_bp.put("/api/preferencias-estudio")
@login_required
def guardar_preferencias_estudio():
    """Guarda las preferencias de aprendizaje del usuario autenticado (HU16)."""
    datos = request.get_json(silent=True)
    if not isinstance(datos, dict):
        return jsonify({"error": "Se requiere un objeto JSON."}), 400

    duracion = datos.get("duracion_sesion_preferida")
    if duracion is None:
        return jsonify({"error": "Debes indicar la duración preferida de sesión."}), 400
    if isinstance(duracion, bool) or not isinstance(duracion, int):
        return jsonify({"error": "La duración preferida debe ser un número entero entre 15 y 240 minutos."}), 400
    if not (15 <= duracion <= 240):
        return jsonify({"error": "La duración preferida debe ser un número entero entre 15 y 240 minutos."}), 400

    franja = datos.get("franja_concentracion")
    if franja is None:
        return jsonify({"error": "Debes indicar la franja preferente de concentración."}), 400
    if not isinstance(franja, str) or franja not in FRANJAS_CONCENTRACION_VALIDAS:
        return jsonify({"error": "La franja de concentración debe ser una de: sin_preferencia, manana, tarde, noche."}), 400

    usuario_id = session["usuario_id"]
    db = get_db()
    with db:
        db.execute(
            """INSERT INTO preferencias_estudio
               (usuario_id, duracion_sesion_preferida, franja_concentracion)
               VALUES (?, ?, ?)
               ON CONFLICT(usuario_id)
               DO UPDATE SET duracion_sesion_preferida = excluded.duracion_sesion_preferida,
                             franja_concentracion = excluded.franja_concentracion""",
            (usuario_id, duracion, franja),
        )
    return jsonify({
        "duracion_sesion_preferida": duracion,
        "franja_concentracion": franja,
    }), 200


def obtener_datos_planificacion(usuario_id):
    """Devuelve dificultad y prioridad de asignaturas y tareas para HU06."""
    db = get_db()
    asignaturas_rows = db.execute(
        """SELECT id, usuario_id, nombre, dificultad, prioridad, minutos_semanales, color
           FROM asignaturas
           WHERE usuario_id = ?
           ORDER BY id DESC""",
        (usuario_id,),
    ).fetchall()
    todos_rows = db.execute(
        """SELECT id, usuario_id, titulo, completada, prioridad, fecha_creacion
           FROM todos
           WHERE usuario_id = ?
           ORDER BY id DESC""",
        (usuario_id,),
    ).fetchall()
    return {
        "asignaturas": [asignatura_to_dict(row) for row in asignaturas_rows],
        "tareas": [todo_to_dict(row) for row in todos_rows],
        "tareas_planificadas": listar_tareas_planificadas(usuario_id),
    }


@planificacion_bp.get("/api/plan/datos")
@login_required
def api_datos_planificacion():
    """Expone dificultad y prioridad de asignaturas y tareas al generador (HU06)."""
    return jsonify(obtener_datos_planificacion(session["usuario_id"])), 200


@planificacion_bp.route("/api/plan/semana", methods=["GET", "POST"])
@login_required
def api_plan_semana():
    """Genera la vista previa del plan semanal a partir de los datos guardados (HU42)."""
    usuario_id = session["usuario_id"]
    datos = request.get_json(silent=True) if request.method == "POST" else None
    if request.method == "POST" and not isinstance(datos, dict):
        return jsonify(error="Se requiere un objeto JSON."), 400
    parametros = datos if datos is not None else request.args
    hoy = obtener_fecha_hoy()
    inicio = parametros.get("inicio", hoy.isoformat())
    try:
        duracion = int(parametros.get("duracion", "60"))
        descanso = int(parametros.get("descanso", "15"))
        if not (25 <= duracion <= 180 and 0 <= descanso <= 60):
            raise ValueError("Duración o descanso fuera de rango.")
        fecha_inicio = date.fromisoformat(inicio)
        if not (hoy - timedelta(days=7) <= fecha_inicio <= hoy + timedelta(days=365)):
            raise ValueError("La fecha debe estar entre hace siete días y dentro de un año.")
        db = get_db()
        materias = [dict(row) for row in db.execute(
            "SELECT id, nombre, dificultad, prioridad, minutos_semanales FROM asignaturas WHERE usuario_id = ? ORDER BY id",
            (usuario_id,),
        ).fetchall()]
        actividades = [dict(row) for row in db.execute(
            """SELECT id, titulo, tipo, fecha_limite, minutos_estimados, minutos_semanales, asignatura_id
               FROM tareas_planificadas WHERE usuario_id = ? AND fecha_limite >= ?
               ORDER BY fecha_limite, id""",
            (usuario_id, inicio),
        ).fetchall()]
        clases = [dict(row) for row in db.execute(
            "SELECT dia_semana, hora_inicio, hora_fin FROM horarios_clases WHERE usuario_id = ?",
            (usuario_id,),
        ).fetchall()]
        periodos = [dict(row) for row in db.execute(
            "SELECT fecha_inicio, fecha_fin FROM periodos_libres WHERE usuario_id = ? AND fecha_fin >= ?",
            (usuario_id, inicio),
        ).fetchall()]
        franja_concentracion = parametros.get("franja_concentracion")
        if not franja_concentracion or franja_concentracion not in FRANJAS_CONCENTRACION_VALIDAS:
            pref_row = db.execute(
                "SELECT franja_concentracion FROM preferencias_estudio WHERE usuario_id = ?",
                (usuario_id,),
            ).fetchone()
            franja_concentracion = pref_row["franja_concentracion"] if pref_row else "sin_preferencia"

        plan = generar_semana(
            fecha_inicio,
            materias,
            actividades,
            clases,
            periodos,
            hora_inicio=parametros.get("desde", "16:00"),
            hora_fin=parametros.get("hasta", "21:00"),
            duracion=duracion,
            descanso=descanso,
            bloqueos=parametros.get("bloqueos", []),
            franja_concentracion=franja_concentracion,
        )
    except (ValueError, TypeError, OverflowError) as exc:
        return jsonify(error=str(exc)), 400
    return jsonify(plan), 200
