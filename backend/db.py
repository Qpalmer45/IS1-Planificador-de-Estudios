"""Gestión de conexiones SQLite e inicialización/migración del esquema."""
from pathlib import Path
import sqlite3
import sys

from flask import g

DEFAULT_DATABASE = Path(__file__).resolve().parent.parent / "todos.db"


def get_database_path():
    """Devuelve la ruta SQLite configurada en app.DATABASE o la ruta por defecto."""
    app_mod = sys.modules.get("app")
    if app_mod is not None and hasattr(app_mod, "DATABASE"):
        return app_mod.DATABASE
    return DEFAULT_DATABASE


def get_db():
    """Obtiene la conexión a la base de datos para la petición actual."""
    # Flask guarda datos de contexto en `g`; así cada petición reutiliza
    # su conexión sin compartirla con otras peticiones.
    if "db" not in g:
        g.db = sqlite3.connect(get_database_path())
        # Permite acceder a las columnas por nombre y hace cumplir las
        # relaciones declaradas con claves foráneas en esta conexión.
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(exception=None):
    """Cierra la conexión al finalizar la petición."""
    # Retira primero la referencia del contexto para que la conexión no se
    # reutilice accidentalmente después de cerrar la petición.
    db = g.pop("db", None)
    if db is not None:
        db.close()


def preparar_tabla_actividades(conn):
    """Amplía el CHECK de tipos de las instalaciones previas conservando sus datos."""
    esquema = conn.execute(
        "SELECT sql FROM sqlite_master WHERE type = 'table' AND name = 'tareas_planificadas'"
    ).fetchone()
    migrar = esquema is not None and "'examen'" not in esquema[0]
    if migrar:
        conn.execute("ALTER TABLE tareas_planificadas RENAME TO actividades_anteriores")
    # HU04: actividades con plazo, independientes de las notas rápidas.
    conn.execute(
        """CREATE TABLE IF NOT EXISTS tareas_planificadas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER NOT NULL REFERENCES usuarios(id) ON DELETE CASCADE,
            titulo TEXT NOT NULL,
            tipo TEXT NOT NULL CHECK (tipo IN ('tarea', 'entrega', 'examen')),
            fecha_limite TEXT NOT NULL,
            minutos_estimados INTEGER NOT NULL CHECK (minutos_estimados > 0),
            minutos_semanales INTEGER NOT NULL DEFAULT 0
        )"""
    )
    if migrar:
        conn.execute(
            """INSERT INTO tareas_planificadas
               (id, usuario_id, titulo, tipo, fecha_limite, minutos_estimados)
               SELECT id, usuario_id, titulo, tipo, fecha_limite, minutos_estimados
               FROM actividades_anteriores"""
        )
        # Los identificadores borrados antes de la migración tampoco se reutilizan.
        conn.execute(
            """UPDATE sqlite_sequence SET seq = max(seq, coalesce(
                   (SELECT seq FROM sqlite_sequence WHERE name = 'actividades_anteriores'), 0))
               WHERE name = 'tareas_planificadas'"""
        )
        conn.execute("DROP TABLE actividades_anteriores")
    if "minutos_semanales" not in [r[1] for r in conn.execute("PRAGMA table_info(tareas_planificadas)")]:
        conn.execute("ALTER TABLE tareas_planificadas ADD COLUMN minutos_semanales INTEGER NOT NULL DEFAULT 0")
    if "asignatura_id" not in [r[1] for r in conn.execute("PRAGMA table_info(tareas_planificadas)")]:
        conn.execute("ALTER TABLE tareas_planificadas ADD COLUMN asignatura_id INTEGER")
    conn.execute(
        """CREATE INDEX IF NOT EXISTS idx_tareas_planificadas_plazo
           ON tareas_planificadas(usuario_id, fecha_limite, id)"""
    )


def agregar_fecha_creacion(conn, tabla):
    """Migra tablas antiguas sin fecha y mantiene el valor por defecto de inserción."""
    if tabla not in ("usuarios", "todos", "asignaturas"):
        raise ValueError(f"Tabla no permitida para migrar fecha_creacion: {tabla}")

    columnas = [row[1] for row in conn.execute(f"PRAGMA table_info({tabla})")]
    if "fecha_creacion" in columnas:
        return

    # SQLite no permite añadir CURRENT_TIMESTAMP como default a una tabla con filas.
    conn.execute(f"ALTER TABLE {tabla} ADD COLUMN fecha_creacion DATETIME")
    conn.execute(
        f"UPDATE {tabla} SET fecha_creacion = CURRENT_TIMESTAMP "
        "WHERE fecha_creacion IS NULL"
    )
    conn.execute(
        f"""CREATE TRIGGER IF NOT EXISTS trg_{tabla}_fecha_creacion
            AFTER INSERT ON {tabla}
            FOR EACH ROW WHEN NEW.fecha_creacion IS NULL
            BEGIN
                UPDATE {tabla}
                SET fecha_creacion = CURRENT_TIMESTAMP
                WHERE id = NEW.id;
            END"""
    )


def initialize_database():
    """Crea las tablas si no existen y aplica migraciones necesarias."""
    # Esta conexión es independiente de la conexión de petición: se utiliza
    # para preparar el esquema al arrancar la aplicación.
    conn = sqlite3.connect(get_database_path())
    try:
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        # Agrupa la creación y migración del esquema en una transacción para
        # confirmar los cambios juntos o revertirlos si ocurre un error.
        with conn:
            conn.execute("BEGIN IMMEDIATE")
            # Tabla de usuarios (HU20 y HU21)
            conn.execute(
                """CREATE TABLE IF NOT EXISTS usuarios (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL DEFAULT '',
                    email TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP
                )"""
            )

            # Lee el esquema instalado para añadir columnas nuevas a bases ya
            # existentes, sin borrar ni recrear los datos de sus usuarios.
            cols_usuarios = [row[1] for row in conn.execute("PRAGMA table_info(usuarios)").fetchall()]
            if "nombre" not in cols_usuarios:
                conn.execute("ALTER TABLE usuarios ADD COLUMN nombre TEXT NOT NULL DEFAULT ''")
            agregar_fecha_creacion(conn, "usuarios")

            # Tabla de To-Dos (HU27, HU12) asociada estrictamente a cada usuario
            conn.execute(
                """CREATE TABLE IF NOT EXISTS todos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    usuario_id INTEGER NOT NULL,
                    titulo TEXT NOT NULL,
                    completada INTEGER NOT NULL DEFAULT 0 CHECK (completada IN (0, 1)),
                    prioridad TEXT NOT NULL DEFAULT 'media' CHECK (prioridad IN ('baja', 'media', 'alta')),
                    fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (usuario_id) REFERENCES usuarios (id) ON DELETE CASCADE
                )"""
            )

            # Conserva compatibilidad con bases previas que todavía no guardaban
            # la fecha de creación o la prioridad de las tareas (HU12).
            cols_todos = [row[1] for row in conn.execute("PRAGMA table_info(todos)").fetchall()]
            agregar_fecha_creacion(conn, "todos")
            if "prioridad" not in cols_todos:
                conn.execute("ALTER TABLE todos ADD COLUMN prioridad TEXT NOT NULL DEFAULT 'media'")

            # HU19: antelación de recordatorios, independiente para cada cuenta.
            conn.execute("""
                CREATE TABLE IF NOT EXISTS preferencias_recordatorios (
                    usuario_id INTEGER PRIMARY KEY REFERENCES usuarios(id) ON DELETE CASCADE,
                    dias_anticipacion INTEGER NOT NULL DEFAULT 7
                        CHECK (dias_anticipacion BETWEEN 0 AND 365)
                )
            """)

            # HU16: preferencias de aprendizaje por usuario.
            conn.execute("""
                CREATE TABLE IF NOT EXISTS preferencias_estudio (
                    usuario_id INTEGER PRIMARY KEY
                        REFERENCES usuarios(id) ON DELETE CASCADE,
                    duracion_sesion_preferida INTEGER NOT NULL DEFAULT 60,
                    franja_concentracion TEXT NOT NULL DEFAULT 'sin_preferencia'
                        CHECK (franja_concentracion IN
                               ('sin_preferencia','manana','tarde','noche'))
                )
            """)

            preparar_tabla_actividades(conn)

            # Cada asignatura pertenece a un usuario y puede consultarse de forma
            # independiente (HU01, HU12).
            conn.execute(
                """CREATE TABLE IF NOT EXISTS asignaturas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    usuario_id INTEGER NOT NULL,
                    nombre TEXT NOT NULL,
                    dificultad TEXT NOT NULL DEFAULT 'media' CHECK (dificultad IN ('baja', 'media', 'alta')),
                    prioridad TEXT NOT NULL DEFAULT 'media' CHECK (prioridad IN ('baja', 'media', 'alta')),
                    fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (usuario_id) REFERENCES usuarios (id) ON DELETE CASCADE
                )"""
            )

            cols_asignaturas = [row[1] for row in conn.execute("PRAGMA table_info(asignaturas)").fetchall()]
            agregar_fecha_creacion(conn, "asignaturas")
            if "dificultad" not in cols_asignaturas:
                conn.execute("ALTER TABLE asignaturas ADD COLUMN dificultad TEXT NOT NULL DEFAULT 'media'")
            if "prioridad" not in cols_asignaturas:
                conn.execute(
                    """ALTER TABLE asignaturas ADD COLUMN prioridad TEXT NOT NULL
                       DEFAULT 'media' CHECK (prioridad IN ('baja', 'media', 'alta'))"""
                )

            if "minutos_semanales" not in [r[1] for r in conn.execute("PRAGMA table_info(asignaturas)")]:
                conn.execute("ALTER TABLE asignaturas ADD COLUMN minutos_semanales INTEGER NOT NULL DEFAULT 0")

            # Color predefinido opcional para distinguir la asignatura en el horario.
            if "color" not in [r[1] for r in conn.execute("PRAGMA table_info(asignaturas)")]:
                conn.execute("ALTER TABLE asignaturas ADD COLUMN color TEXT NOT NULL DEFAULT ''")

            # Cada tema organiza un bloque de apuntes dentro de una asignatura.
            conn.execute(
                """CREATE TABLE IF NOT EXISTS temas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    usuario_id INTEGER NOT NULL,
                    asignatura_id INTEGER NOT NULL,
                    titulo TEXT NOT NULL,
                    contenido TEXT NOT NULL DEFAULT '',
                    estudiado INTEGER NOT NULL DEFAULT 0 CHECK (estudiado IN (0, 1)),
                    FOREIGN KEY (usuario_id) REFERENCES usuarios (id) ON DELETE CASCADE,
                    FOREIGN KEY (asignatura_id) REFERENCES asignaturas (id) ON DELETE CASCADE
                )"""
            )

            # Horario de clases semanal recurrente por asignatura
            conn.execute(
                """CREATE TABLE IF NOT EXISTS horarios_clases (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    usuario_id INTEGER NOT NULL,
                    asignatura_id INTEGER NOT NULL,
                    dia_semana TEXT NOT NULL CHECK (dia_semana IN ('lunes', 'martes', 'miercoles', 'jueves', 'viernes', 'sabado', 'domingo')),
                    hora_inicio TEXT NOT NULL,
                    hora_fin TEXT NOT NULL,
                    aula TEXT NOT NULL DEFAULT '',
                    fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (usuario_id) REFERENCES usuarios (id) ON DELETE CASCADE,
                    FOREIGN KEY (asignatura_id) REFERENCES asignaturas (id) ON DELETE CASCADE
                )"""
            )
            conn.execute(
                """CREATE INDEX IF NOT EXISTS idx_horarios_usuario_dia
                   ON horarios_clases(usuario_id, dia_semana)"""
            )

            # Días y períodos libres (festivos, vacaciones o días no lectivos)
            conn.execute(
                """CREATE TABLE IF NOT EXISTS periodos_libres (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    usuario_id INTEGER NOT NULL,
                    fecha_inicio TEXT NOT NULL,
                    fecha_fin TEXT NOT NULL,
                    motivo TEXT NOT NULL DEFAULT '',
                    fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (usuario_id) REFERENCES usuarios (id) ON DELETE CASCADE
                )"""
            )
            conn.execute(
                """CREATE INDEX IF NOT EXISTS idx_periodos_libres_usuario
                   ON periodos_libres(usuario_id, fecha_inicio, fecha_fin)"""
            )
    finally:
        # La inicialización no mantiene una conexión abierta durante el uso normal.
        conn.close()
