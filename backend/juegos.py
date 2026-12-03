"""API de escudos de perfil, reto diario de ajedrez y juegos mentales (HU44-HU47)."""
from datetime import date
import hashlib
import json
import random
import sys
import time
import urllib.request

from flask import Blueprint, jsonify, request

juegos_bp = Blueprint("juegos", __name__)

# Catálogo de escudos de las cinco grandes ligas y Segunda División española.
CLUB_LEAGUES = {
    "esp.1": "LaLiga EA Sports",
    "esp.2": "LaLiga Hypermotion (Segunda)",
    "eng.1": "Premier League",
    "ger.1": "Bundesliga",
    "ita.1": "Serie A",
    "fra.1": "Ligue 1",
}
_club_cache = {}

# HU44: puzzles externos (datos abiertos de Lichess) mediante Chess Puzzle API.
_chess_cache = {}
CHESS_PUZZLE_API = "https://chess.mauriulloa.com/v1/puzzles"

# Reserva local cuando el servicio externo no responde o devuelve un lote incompleto.
CHESS_FALLBACK = [
    {"id": "local-a", "fen": "k7/8/1QK5/8/8/8/8/8 w - - 0 1", "color": "white", "rating": 600, "move": "b6b7"},
    {"id": "local-b", "fen": "7k/8/5KQ1/8/8/8/8/8 w - - 0 1", "color": "white", "rating": 600, "move": "g6g7"},
    {"id": "local-c", "fen": "8/8/8/8/8/1QK5/8/k7 w - - 0 1", "color": "white", "rating": 600, "move": "b3b2"},
    {"id": "local-d", "fen": "8/8/8/8/8/5KQ1/8/7k w - - 0 1", "color": "white", "rating": 600, "move": "g3g2"},
    {"id": "local-e", "fen": "k7/2K5/1Q6/8/8/8/8/8 w - - 0 1", "color": "white", "rating": 600, "move": "b6b7"},
]


def _resolve_hook(name, default_fn):
    """Permite que los parches de prueba sobre app.<name> surtan efecto en el blueprint."""
    app_mod = sys.modules.get("app")
    fn = getattr(app_mod, name, None) if app_mod is not None else None
    if fn is not None and fn is not default_fn:
        return fn
    return default_fn


def _chess_fetch_json(url):
    """Descarga y decodifica un JSON de la API externa de ajedrez (HU44)."""
    req = urllib.request.Request(url, headers={"User-Agent": "StudyPlan/1.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=8) as response:
        return json.load(response)


def _chess_daily_set(today):
    """Obtiene cinco problemas de mate en una jugada; reutiliza el mismo lote durante el día."""
    cached = _chess_cache.get(today)
    if cached:
        return cached
    fetch_fn = _resolve_hook("_chess_fetch_json", _chess_fetch_json)
    try:
        raw = fetch_fn(CHESS_PUZZLE_API + "/random?themes=mateIn1&count=5")
        items = raw if isinstance(raw, list) else (
            raw.get("puzzles", raw.get("data", [])) if isinstance(raw, dict) else []
        )
        if isinstance(items, dict):
            items = items.get("puzzles", items.get("items", []))
        if not isinstance(items, list):
            raise ValueError("Formato de problemas no reconocido")
        puzzles = []
        for item in items:
            if not isinstance(item, dict):
                continue
            ident = str(item.get("id", ""))
            fen = item.get("positionFen")
            color = item.get("solverColor")
            if not ident.isalnum() or not isinstance(fen, str) or color not in ("white", "black"):
                continue
            solution = fetch_fn(CHESS_PUZZLE_API + "/" + ident + "/solution")
            moves = solution.get("solution", []) if isinstance(solution, dict) else []
            if not isinstance(moves, list) or len(moves) != 1 or not isinstance(moves[0], str) or len(moves[0]) not in (4, 5):
                continue
            puzzles.append({"id": ident, "fen": fen, "color": color, "rating": item.get("rating"), "move": moves[0]})
            if len(puzzles) == 5:
                break
        if len(puzzles) != 5 or len({p["id"] for p in puzzles}) != 5:
            raise ValueError("La API no devolvió cinco mates en una jugada válidos")
    except (OSError, ValueError, KeyError, TypeError, TimeoutError):
        puzzles = [dict(p) for p in CHESS_FALLBACK]
    _chess_cache.clear()
    _chess_cache[today] = puzzles
    return puzzles


@juegos_bp.get("/api/perfil/escudos")
def api_perfil_escudos():
    """Devuelve equipos y URLs de escudos de una liga permitida, con caché."""
    liga = request.args.get("liga", "")
    if liga not in CLUB_LEAGUES:
        return jsonify({"error": "Liga no válida"}), 400
    cached = _club_cache.get(liga)
    if cached and time.time() - cached["timestamp"] < 86400:
        return jsonify({"liga": liga, "nombre": CLUB_LEAGUES[liga], "equipos": cached["equipos"]})
    url = "https://site.api.espn.com/apis/site/v2/sports/soccer/" + liga + "/teams?limit=100"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "StudyPlan/1.0", "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=8) as response:
            data = json.load(response)
        equipos = []
        for sport in data.get("sports", []):
            for league in sport.get("leagues", []):
                for entry in league.get("teams", []):
                    team = entry.get("team", {})
                    logos = team.get("logos") or []
                    logo = next(
                        (x.get("href") for x in logos if isinstance(x, dict) and x.get("href", "").startswith("https://")),
                        None,
                    )
                    name = team.get("displayName")
                    team_id = str(team.get("id", ""))
                    if team_id.isdigit() and name and logo:
                        equipos.append({"id": team_id, "nombre": name, "escudo": logo})
        equipos.sort(key=lambda item: item["nombre"].casefold())
        if not equipos:
            raise ValueError("La fuente no ha devuelto escudos")
        _club_cache[liga] = {"timestamp": time.time(), "equipos": equipos}
        return jsonify({"liga": liga, "nombre": CLUB_LEAGUES[liga], "equipos": equipos})
    except (OSError, ValueError, KeyError, TypeError):
        if cached:
            return jsonify({"liga": liga, "nombre": CLUB_LEAGUES[liga], "equipos": cached["equipos"], "cache": True})
        return jsonify({"error": "No se han podido cargar los escudos de esta liga. Inténtalo de nuevo."}), 503


@juegos_bp.get("/api/ajedrez/diario")
def api_ajedrez_diario():
    """Devuelve los cinco ejercicios de mate en una jugada del día, sin la solución (HU44)."""
    try:
        daily_fn = _resolve_hook("_chess_daily_set", _chess_daily_set)
        puzzles = daily_fn(date.today().isoformat())
        return jsonify({
            "fecha": date.today().isoformat(),
            "ejercicios": [
                {"id": p["id"], "fen": p["fen"], "color": p["color"], "rating": p["rating"]}
                for p in puzzles
            ],
        })
    except (OSError, ValueError, KeyError, TypeError):
        return jsonify({"error": "No se han podido cargar los cinco ejercicios de ajedrez."}), 503


@juegos_bp.post("/api/ajedrez/comprobar")
def api_ajedrez_comprobar():
    """Comprueba en el servidor si el movimiento propuesto resuelve el ejercicio del día."""
    data = request.get_json(silent=True) or {}
    ident, move = data.get("id"), data.get("movimiento")
    if not isinstance(ident, str) or not isinstance(move, str) or len(move) not in (4, 5):
        return jsonify({"error": "Movimiento inválido"}), 400
    try:
        daily_fn = _resolve_hook("_chess_daily_set", _chess_daily_set)
        puzzles = daily_fn(date.today().isoformat())
    except (OSError, ValueError, KeyError, TypeError):
        return jsonify({"error": "Servicio de ajedrez no disponible"}), 503
    puzzle = next((p for p in puzzles if p["id"] == ident), None)
    if puzzle is None:
        return jsonify({"error": "Ejercicio no disponible hoy"}), 404
    return jsonify({"correcto": move.lower() == puzzle["move"].lower()})


def _sudoku_daily(date_string):
    """Genera de forma determinista el tablero y la solución del Sudoku de una fecha."""
    seed = int.from_bytes(hashlib.sha256(date_string.encode("utf-8")).digest()[:8], "big")
    rng = random.Random(seed)
    base = [0, 1, 2]

    def shuffled_bands():
        groups = rng.sample(base, 3)
        return [g * 3 + x for g in groups for x in rng.sample(base, 3)]

    rows, cols = shuffled_bands(), shuffled_bands()
    digits = rng.sample(range(1, 10), 9)
    solution = [[digits[(rows[r] * 3 + rows[r] // 3 + cols[c]) % 9] for c in range(9)] for r in range(9)]
    board = [row[:] for row in solution]
    for pos in rng.sample(range(81), 45):
        board[pos // 9][pos % 9] = 0
    return board, solution


@juegos_bp.get("/api/juegos/sudoku/diario")
def api_sudoku_daily():
    """Devuelve el tablero del Sudoku diario sin revelar la solución."""
    today = date.today().isoformat()
    board, _ = _sudoku_daily(today)
    return jsonify({"fecha": today, "tablero": board})


@juegos_bp.post("/api/juegos/sudoku/comprobar")
def api_sudoku_check():
    """Valida el tablero enviado: conserva las pistas y comprueba si está completo."""
    data = request.get_json(silent=True) or {}
    board = data.get("tablero")
    if not isinstance(board, list) or len(board) != 9 or any(
        not isinstance(row, list) or len(row) != 9 or any(type(x) is not int or not 0 <= x <= 9 for x in row)
        for row in board
    ):
        return jsonify({"error": "Tablero inválido"}), 400
    initial, _ = _sudoku_daily(date.today().isoformat())
    if any(initial[r][c] and board[r][c] != initial[r][c] for r in range(9) for c in range(9)):
        return jsonify({"error": "No se pueden modificar las pistas"}), 400
    expected = set(range(1, 10))
    complete = (
        all(set(row) == expected for row in board)
        and all({board[r][c] for r in range(9)} == expected for c in range(9))
        and all(
            {board[r][c] for r in range(br, br + 3) for c in range(bc, bc + 3)} == expected
            for br in (0, 3, 6) for bc in (0, 3, 6)
        )
    )
    return jsonify({"completo": complete, "restantes": sum(x == 0 for row in board for x in row)})


@juegos_bp.get("/api/juegos/configuracion")
def api_games_config():
    """Expone la configuración compartida de los juegos mentales al cliente y a los tests."""
    return jsonify({
        "version": 1,
        "2048": {"tamano": 4, "objetivo": 2048},
        "simon": {"colores": 4, "max_rondas": 99},
    })
