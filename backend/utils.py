"""Utilidades comunes, zona horaria, decorador de sesión y validadores."""
from datetime import date, datetime, timedelta, tzinfo
from functools import wraps
import re
import sys
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from flask import jsonify, redirect, request, session, url_for

# Niveles válidos para dificultad y prioridad de asignaturas y tareas (HU12)
NIVELES_DIFICULTAD = ("baja", "media", "alta")
NIVELES_PRIORIDAD = ("baja", "media", "alta")

# Colores predefinidos que el usuario puede asignar a cada asignatura en el horario.
COLORES_ASIGNATURA = ("azul", "verde", "morado", "naranja", "rosa",
                      "turquesa", "ambar", "indigo", "cian", "rojo")

FRANJAS_CONCENTRACION_VALIDAS = ("sin_preferencia", "manana", "tarde", "noche")
DIAS_SEMANA_VALIDOS = ("lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo")
HORA_REGEX = re.compile(r"^([01]\d|2[0-3]):[0-5]\d$")

MAPA_DIAS_SEMANA_PYTHON = {
    0: "lunes",
    1: "martes",
    2: "miercoles",
    3: "jueves",
    4: "viernes",
    5: "sabado",
    6: "domingo",
}

try:
    ZONA_PLANIFICADOR = ZoneInfo("Europe/Madrid")
except (ZoneInfoNotFoundError, Exception):
    class _FallbackMadrid(tzinfo):
        """Zona horaria de reserva si el sistema no tiene datos de Europe/Madrid."""
        key = "Europe/Madrid"

        def utcoffset(self, dt):
            return timedelta(hours=1)

        def dst(self, dt):
            return timedelta(0)

        def tzname(self, dt):
            return "CET"

    ZONA_PLANIFICADOR = _FallbackMadrid()


def hoy_planificador():
    """Devuelve la fecha de 'hoy' en la zona horaria del planificador (Europe/Madrid)."""
    return datetime.now(ZONA_PLANIFICADOR).date()


def obtener_fecha_hoy():
    """Resuelve hoy_planificador permitiendo parches sobre el módulo app en pruebas."""
    app_mod = sys.modules.get("app")
    fn = getattr(app_mod, "hoy_planificador", None) if app_mod is not None else None
    if fn is not None and fn is not hoy_planificador:
        return fn()
    return hoy_planificador()


def login_required(f):
    """Decorador para proteger rutas y APIs que requieren autenticación."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # La API informa el problema con JSON y estado HTTP; las páginas
        # tradicionales redirigen a la vista de inicio de sesión.
        if "usuario_id" not in session:
            if request.path.startswith("/api/"):
                return jsonify({"error": "No has iniciado sesión o tu sesión ha expirado."}), 401
            return redirect(url_for("auth.login_view"))
        # Si existe usuario en la sesión, continúa con la vista protegida.
        return f(*args, **kwargs)
    return decorated_function


def normalizar_dia_semana(dia):
    """Normaliza el día de la semana eliminando tildes y espacios."""
    if not isinstance(dia, str):
        return None
    d = dia.strip().lower()
    tildes = {"miércoles": "miercoles", "sábado": "sabado"}
    return tildes.get(d, d)


def es_hora_valida(hora_str):
    """Valida que una cadena tenga el formato de hora HH:MM (24 horas)."""
    return isinstance(hora_str, str) and bool(HORA_REGEX.match(hora_str.strip()))


def es_fecha_iso_valida(fecha_str):
    """Valida que una cadena tenga formato AAAA-MM-DD y sea fecha válida."""
    if not isinstance(fecha_str, str):
        return False
    try:
        f = date.fromisoformat(fecha_str.strip())
        return f.isoformat() == fecha_str.strip()
    except (ValueError, TypeError):
        return False


def validar_minutos_semanales(valor):
    """Valida que el objetivo semanal de estudio sea un entero entre 0 y 10080 minutos."""
    if type(valor) is not int or not 0 <= valor <= 10080:
        raise ValueError("El tiempo semanal debe ser un entero entre 0 y 10080 minutos.")
    return valor
