"""Generador semanal: objetivos y reparto ponderado de las franjas disponibles."""
from datetime import date, timedelta

DIAS = ("lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo")
PESO = {"baja": 1, "media": 2, "alta": 3}
FRANJAS_CONCENTRACION = {
    "manana": (8 * 60, 14 * 60),
    "tarde": (14 * 60, 20 * 60),
    "noche": (20 * 60, 23 * 60 + 59),
}


def minutos(hora):
    """Convierte una hora 'HH:MM' a minutos desde medianoche; rechaza formatos inválidos."""
    partes = hora.split(":")
    if len(partes) != 2 or not all(p.isdigit() for p in partes):
        raise ValueError("Hora inválida; usa HH:MM.")
    h, m = map(int, partes)
    if not (0 <= h <= 23 and 0 <= m <= 59):
        raise ValueError("Hora fuera de rango.")
    return h * 60 + m


def formato(valor):
    """Convierte una cantidad de minutos desde medianoche a la cadena 'HH:MM'."""
    return f"{valor // 60:02d}:{valor % 60:02d}"


def _normalizar_inicio(inicio):
    """Valida y convierte la fecha inicial de la semana a objeto `date`."""
    if isinstance(inicio, str):
        inicio = date.fromisoformat(inicio)
    if not isinstance(inicio, date):
        raise ValueError("Fecha inválida.")
    return inicio


def _validar_configuracion_horaria(hora_inicio, hora_fin, duracion, descanso):
    """Valida la franja diaria, duración de sesión y descanso en minutos."""
    desde, hasta = minutos(hora_inicio), minutos(hora_fin)
    if (
        type(duracion) is not int
        or type(descanso) is not int
        or not 25 <= duracion <= 180
        or not 0 <= descanso <= 60
        or desde >= hasta
    ):
        raise ValueError("Franja, duración o descanso inválidos.")
    return desde, hasta


def _normalizar_bloqueos(inicio, bloqueos):
    """Valida y normaliza los bloqueos puntuales pertenecientes a la semana."""
    bloqueos = [] if bloqueos is None else bloqueos
    if not isinstance(bloqueos, list) or len(bloqueos) > 100:
        raise ValueError("Demasiados bloqueos.")
    fechas_semana = {(inicio + timedelta(days=i)).isoformat() for i in range(7)}
    normalizados = []
    for item in bloqueos:
        if not isinstance(item, dict) or item.get("fecha") not in fechas_semana:
            raise ValueError("Fecha del bloqueo fuera de la semana.")
        a, b = minutos(item.get("inicio", "")), minutos(item.get("fin", ""))
        motivo = item.get("motivo")
        if a >= b or not isinstance(motivo, str) or not motivo.strip() or len(motivo.strip()) > 120:
            raise ValueError("Bloqueo inválido: revisa horas y motivo.")
        normalizados.append({
            "fecha": item["fecha"],
            "inicio": formato(a),
            "fin": formato(b),
            "motivo": motivo.strip(),
        })
    return normalizados


def _preparar_actividades(actividades, inicio):
    """Filtra tareas y entregas vigentes desde `inicio` y las ordena por plazo."""
    pendientes = []
    for act in actividades:
        try:
            fecha = date.fromisoformat(act["fecha_limite"])
        except (KeyError, TypeError, ValueError):
            continue
        if fecha < inicio or act.get("tipo") == "examen":
            continue
        item = dict(act)
        item["_fecha"] = fecha
        item["_restante"] = max(0, int(item.get("minutos_estimados", 0)))
        pendientes.append(item)
    pendientes.sort(key=lambda a: (a["_fecha"], a["id"]))
    return pendientes


def _extraer_franjas_libres(ocupados, desde, hasta):
    """Calcula los huecos disponibles entre intervalos ocupados dentro de [desde, hasta]."""
    franjas = []
    cursor = desde
    for a, b in ocupados + [(hasta, hasta)]:
        if b <= cursor:
            continue
        if a > cursor:
            franjas.append((cursor, min(a, hasta)))
        cursor = max(cursor, b)
        if cursor >= hasta:
            break
    return franjas


def _inicializar_dias(inicio, clases, periodos, normalizados, desde, hasta):
    """Construye la estructura inicial de los siete días con sus franjas libres."""
    sesiones_dia = []
    for desplazamiento in range(7):
        actual = inicio + timedelta(days=desplazamiento)
        fecha = actual.isoformat()
        dia_nombre = DIAS[actual.weekday()]
        libre = any(p["fecha_inicio"] <= fecha <= p["fecha_fin"] for p in periodos)
        bloqueos_dia = [dict(b) for b in normalizados if b["fecha"] == fecha]
        if libre:
            franjas = []
        else:
            ocupados = sorted(
                [(minutos(c["hora_inicio"]), minutos(c["hora_fin"]))
                 for c in clases if c["dia_semana"] == dia_nombre]
                + [(minutos(b["inicio"]), minutos(b["fin"])) for b in bloqueos_dia]
            )
            franjas = _extraer_franjas_libres(ocupados, desde, hasta)
        sesiones_dia.append({
            "fecha": fecha,
            "dia": dia_nombre,
            "libre": libre,
            "sesiones": [],
            "bloqueos": bloqueos_dia,
            "_franjas": franjas,
        })
    return sesiones_dia


def _franjas_para_fase(franjas_list, franja_rango, fase):
    """Devuelve las franjas ordenadas según la fase y la preferencia horaria."""
    if not franja_rango:
        return franjas_list
    pref_start, pref_end = franja_rango
    preferidas = []
    resto = []
    for a, b in franjas_list:
        if a < pref_end and b > pref_start:
            inter_start = max(a, pref_start)
            inter_end = min(b, pref_end)
            if a < inter_start:
                resto.append((a, inter_start))
            if inter_start < inter_end:
                preferidas.append((inter_start, inter_end))
            if inter_end < b:
                resto.append((inter_end, b))
        else:
            resto.append((a, b))
    if fase == "extras":
        return preferidas
    return preferidas + resto


def _peso_materia(materia):
    """Peso de una materia: prioridad × dificultad (valores desconocidos cuentan como 'media')."""
    return PESO.get(materia.get("prioridad"), 2) * PESO.get(materia.get("dificultad"), 2)


def _orden_carga(candidato, fecha, usados_m, usados_a):
    """Equilibra carga por prioridad y urgencia de las actividades."""
    _, _, _, _, tipo, objeto, _, _ = candidato
    if tipo == "materia":
        return (usados_m[objeto["id"]] / _peso_materia(objeto), "9999-12-31", objeto["id"])
    dias_restantes = max(0, (objeto["_fecha"] - fecha).days)
    urgencia = 1 + 1 / (dias_restantes + 1)
    return (
        usados_a[objeto["id"]] / (PESO["media"] * urgencia),
        objeto["_fecha"].isoformat(),
        objeto["id"],
    )


def _examen_mas_proximo(actividades, asignatura_id, fecha_str):
    """Devuelve el examen futuro más próximo de una asignatura, o None."""
    return min(
        (a for a in actividades
         if a.get("tipo") == "examen"
         and a.get("asignatura_id") == asignatura_id
         and a.get("fecha_limite", "") >= fecha_str),
        key=lambda a: a["fecha_limite"],
        default=None,
    )


def _candidatos_objetivos(fecha_str, fecha, materias, actividades, pendientes, usados_m, usados_a):
    """Reúne materias y actividades con objetivo semanal o plazo pendiente."""
    candidatos = []
    for m in materias:
        falta = max(0, int(m.get("minutos_semanales") or 0) - usados_m[m["id"]])
        if falta:
            examen = _examen_mas_proximo(actividades, m["id"], fecha_str)
            candidatos.append((
                0 if examen else 1,
                examen["fecha_limite"] if examen else "9999-12-31",
                -_peso_materia(m),
                m["id"],
                "materia",
                m,
                falta,
                examen,
            ))
    for a in pendientes:
        if a["_fecha"] >= fecha:
            limite = int(a.get("minutos_semanales") or 0)
            falta = (min(a["_restante"], max(0, limite - usados_a[a["id"]]))
                     if limite else a["_restante"])
            if falta:
                candidatos.append((1, a["fecha_limite"], 0, a["id"], "actividad", a, falta, None))
    return candidatos


def _candidatos_extras(fecha, materias, pendientes, duracion):
    """Reúne candidatos para rellenar huecos restantes en la fase adicional."""
    candidatos = [
        (0, "9999-12-31", -_peso_materia(m), m["id"], "materia", m, duracion, None)
        for m in materias
    ]
    for a in pendientes:
        if a["_fecha"] >= fecha and a["_restante"] > 0 and not a.get("minutos_semanales"):
            candidatos.append((1, a["fecha_limite"], 0, a["id"], "actividad", a, a["_restante"], None))
    return candidatos


def _registrar_sesion(dia_fecha, inicio_min, fin_min, tipo, objeto, examen,
                      materias, usados_m, usados_a):
    """Actualiza acumuladores de uso y construye el diccionario de la sesión."""
    bloque = fin_min - inicio_min
    if tipo == "materia":
        materia = objeto
        usados_m[materia["id"]] += bloque
        actividad = examen["titulo"] if examen else None
        tipo_actividad = "examen" if examen else None
    else:
        materia = next((m for m in materias if m["id"] == objeto.get("asignatura_id")), None)
        objeto["_restante"] -= bloque
        usados_a[objeto["id"]] += bloque
        actividad, tipo_actividad = objeto["titulo"], objeto["tipo"]
    return {
        "fecha": dia_fecha,
        "inicio": formato(inicio_min),
        "fin": formato(fin_min),
        "asignatura_id": materia["id"] if materia else None,
        "asignatura": materia["nombre"] if materia else "Actividad pendiente",
        "actividad": actividad,
        "tipo": tipo_actividad,
    }


def _llenar_franja(comienzo, final_franja, dia_fecha, fecha, fase, materias,
                   actividades, pendientes, usados_m, usados_a, duracion, descanso):
    """Asigna sesiones consecutivas dentro de una franja horaria disponible."""
    sesiones = []
    cursor = comienzo
    while cursor < final_franja:
        if fase == "objetivos":
            candidatos = _candidatos_objetivos(
                dia_fecha, fecha, materias, actividades, pendientes, usados_m, usados_a
            )
        else:
            candidatos = _candidatos_extras(fecha, materias, pendientes, duracion)
        capacidad = final_franja - cursor
        candidatos = [c for c in candidatos if min(duracion, c[6]) <= capacidad]
        if not candidatos:
            break
        if fase == "extras":
            candidatos.sort(key=lambda c: _orden_carga(c, fecha, usados_m, usados_a))
        else:
            candidatos.sort(key=lambda c: (c[0], _orden_carga(c, fecha, usados_m, usados_a)))
        _, _, _, _, tipo, objeto, restante, examen = candidatos[0]
        bloque = min(duracion, restante, capacidad)
        if bloque <= 0:
            break
        fin = cursor + bloque
        sesiones.append(_registrar_sesion(
            dia_fecha, cursor, fin, tipo, objeto, examen, materias, usados_m, usados_a
        ))
        cursor = fin + descanso
    return sesiones


def _recalcular_franjas_restantes(franjas_dia, nuevas_sesiones, descanso):
    """Descuenta las sesiones ya asignadas de las franjas libres del día."""
    franjas = []
    for a, b in franjas_dia:
        cursor = a
        for ses in nuevas_sesiones:
            si, sf = minutos(ses["inicio"]), minutos(ses["fin"])
            if a <= si < b:
                if si > cursor:
                    franjas.append((cursor, si))
                cursor = max(cursor, sf + descanso)
        if cursor < b:
            franjas.append((cursor, b))
    return franjas


def _planificar_dia_fase(dia, fase, materias, actividades, pendientes, usados_m, usados_a,
                         franja_rango, duracion, descanso):
    """Planifica un día completo para la fase indicada ('objetivos' o 'extras')."""
    fecha = date.fromisoformat(dia["fecha"])
    nuevas = []
    for comienzo, final_franja in _franjas_para_fase(dia["_franjas"], franja_rango, fase):
        nuevas.extend(_llenar_franja(
            comienzo, final_franja, dia["fecha"], fecha, fase,
            materias, actividades, pendientes, usados_m, usados_a, duracion, descanso,
        ))
    nuevas.sort(key=lambda s: s["inicio"])
    if fase == "objetivos":
        dia["sesiones"] = list(nuevas)
        # En fase extras se recalculan los huecos después de reservar sesiones de objetivos.
        dia["_franjas"] = _recalcular_franjas_restantes(dia["_franjas"], nuevas, descanso)
    else:
        dia["sesiones"].extend(nuevas)
        dia["sesiones"].sort(key=lambda s: s["inicio"])


def _calcular_deficits(materias, pendientes, usados_m, usados_a):
    """Calcula los minutos semanales no cubiertos para materias y actividades."""
    deficit = {
        m["id"]: max(0, int(m.get("minutos_semanales") or 0) - usados_m[m["id"]])
        for m in materias
    }
    deficit_actividades = {
        a["id"]: max(0, min(a["_restante"] + usados_a[a["id"]],
                            int(a.get("minutos_semanales") or 0)) - usados_a[a["id"]])
        for a in pendientes if a.get("minutos_semanales")
    }
    return deficit, deficit_actividades


def generar_semana(inicio, asignaturas, actividades, clases, periodos, *,
                   hora_inicio="16:00", hora_fin="21:00", duracion=60, descanso=15,
                   bloqueos=None, franja_concentracion="sin_preferencia"):
    """Genera el plan semanal de estudio repartiendo las franjas libres.

    Recibe las asignaturas, las actividades con plazo, las clases semanales y
    los períodos libres del usuario, y devuelve una vista previa (no se
    persiste) con las sesiones de cada día, los minutos asignados por
    asignatura y por actividad, y los déficits de los objetivos semanales que
    no han cabido en la semana.

    Parámetros principales:
        inicio: fecha 'AAAA-MM-DD' o `date` del lunes de la semana a planificar.
        asignaturas: materias con `minutos_semanales`, `prioridad` y `dificultad`.
        actividades: tareas, entregas y exámenes con `fecha_limite`.
        clases: bloques semanales recurrentes por `dia_semana`.
        periodos: rangos de fechas libres (festivos, vacaciones) que bloquean
            por completo los días que coincidan.
        bloqueos: compromisos puntuales de un día concreto con motivo.
        franja_concentracion: preferencia horaria ('manana', 'tarde', 'noche'
            o 'sin_preferencia') para ordenar las franjas disponibles.
    """
    inicio = _normalizar_inicio(inicio)
    desde, hasta = _validar_configuracion_horaria(hora_inicio, hora_fin, duracion, descanso)
    franja_rango = FRANJAS_CONCENTRACION.get(franja_concentracion)
    normalizados = _normalizar_bloqueos(inicio, bloqueos)

    materias = sorted([dict(m) for m in asignaturas], key=lambda m: m["id"])
    pendientes = _preparar_actividades(actividades, inicio)
    usados_m = {m["id"]: 0 for m in materias}
    usados_a = {a["id"]: 0 for a in pendientes}
    sesiones_dia = _inicializar_dias(inicio, clases, periodos, normalizados, desde, hasta)

    # Primero objetivos semanales de asignaturas y actividades con plazos;
    # después se asignan las franjas restantes según carga y urgencia.
    for fase in ("objetivos", "extras"):
        for dia in sesiones_dia:
            _planificar_dia_fase(
                dia, fase, materias, actividades, pendientes,
                usados_m, usados_a, franja_rango, duracion, descanso,
            )

    deficit, deficit_actividades = _calcular_deficits(materias, pendientes, usados_m, usados_a)
    for dia in sesiones_dia:
        dia.pop("_franjas")
    return {
        "dias": sesiones_dia,
        "total_sesiones": sum(len(d["sesiones"]) for d in sesiones_dia),
        "objetivos_asignaturas": [
            {"id": m["id"], "nombre": m.get("nombre", ""), "minutos": int(m.get("minutos_semanales") or 0)}
            for m in materias
        ],
        "minutos_por_asignatura": usados_m,
        "minutos_por_actividad": usados_a,
        "deficit_minutos_por_asignatura": deficit,
        "deficit_minutos_por_actividad": deficit_actividades,
        "vista_previa": True,
    }
