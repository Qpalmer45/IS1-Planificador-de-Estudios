"""API de recordatorios y configuración de aviso anticipado (HU19)."""
from datetime import date, timedelta

from flask import Blueprint, jsonify, request, session

from backend.db import get_db
from backend.utils import login_required, obtener_fecha_hoy

recordatorios_bp = Blueprint("recordatorios", __name__)


@recordatorios_bp.route("/api/recordatorios/configuracion", methods=["GET", "PUT"])
@login_required
def configurar_recordatorios():
    """Consultar o guardar los días de aviso anticipado del usuario autenticado."""
    usuario_id = session["usuario_id"]
    db = get_db()
    if request.method == "PUT":
        datos = request.get_json(silent=True)
        if not isinstance(datos, dict):
            return jsonify({"error": "Se requiere un objeto JSON"}), 400
        dias = datos.get("dias_anticipacion")
        if type(dias) is not int or not 0 <= dias <= 365:
            return jsonify({"error": "La antelación debe ser un entero entre 0 y 365 días"}), 400
        with db:
            db.execute(
                """INSERT INTO preferencias_recordatorios (usuario_id, dias_anticipacion)
                   VALUES (?, ?) ON CONFLICT(usuario_id)
                   DO UPDATE SET dias_anticipacion = excluded.dias_anticipacion""",
                (usuario_id, dias),
            )
        return jsonify({"dias_anticipacion": dias}), 200
    fila = db.execute(
        "SELECT dias_anticipacion FROM preferencias_recordatorios WHERE usuario_id = ?",
        (usuario_id,),
    ).fetchone()
    return jsonify({"dias_anticipacion": fila["dias_anticipacion"] if fila else 7}), 200


@recordatorios_bp.route("/api/recordatorios", methods=["GET"])
@login_required
def obtener_recordatorios():
    """Devuelve las tareas, entregas y exámenes próximos dentro del periodo de aviso (HU19)."""
    usuario_id = session["usuario_id"]
    hoy = obtener_fecha_hoy()
    db = get_db()
    preferencia = db.execute(
        "SELECT dias_anticipacion FROM preferencias_recordatorios WHERE usuario_id = ?",
        (usuario_id,),
    ).fetchone()
    dias_anticipacion = preferencia["dias_anticipacion"] if preferencia else 7
    limite_dias = hoy + timedelta(days=dias_anticipacion)
    recordatorios = []

    try:
        # HU19 CA02: cada aviso indica su asignatura si la tiene. El JOIN exige
        # que la asignatura sea del mismo usuario para no mostrar datos ajenos.
        proximas = db.execute(
            """SELECT t.id, t.tipo, t.titulo, t.fecha_limite, a.nombre AS asignatura
               FROM tareas_planificadas t
               LEFT JOIN asignaturas a
                 ON a.id = t.asignatura_id AND a.usuario_id = t.usuario_id
               WHERE t.usuario_id = ? AND t.fecha_limite BETWEEN ? AND ?
               ORDER BY t.fecha_limite, t.id""",
            (usuario_id, hoy.isoformat(), limite_dias.isoformat()),
        )
        for fila in proximas:
            dias = (date.fromisoformat(fila["fecha_limite"]) - hoy).days
            if fila["tipo"] == "examen":
                mensaje = "El examen es hoy" if dias == 0 else f"Examen en {dias} día(s)"
            else:
                mensaje = "Vence hoy" if dias == 0 else f"Vence en {dias} día(s)"
            recordatorios.append({
                "id": f"hu04-{fila['id']}",
                "tipo": fila["tipo"].capitalize(),
                "titulo": fila["titulo"],
                "asignatura": fila["asignatura"],
                "fecha": fila["fecha_limite"],
                "dias_restantes": dias,
                "mensaje": mensaje,
                "urgencia": "alta" if dias <= 1 else ("media" if dias <= 3 else "baja"),
            })

        recordatorios.sort(key=lambda item: item["dias_restantes"])

        return jsonify({
            "status": "success",
            "total": len(recordatorios),
            "dias_anticipacion": dias_anticipacion,
            "recordatorios": recordatorios,
        }), 200

    except Exception as e:
        return jsonify({"status": "error", "mensaje": str(e)}), 500
