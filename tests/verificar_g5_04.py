"""Desde la raíz, con el historial Git completo, ejecutar python tests/verificar_g5_04.py."""
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
REV = "16542263a5710e2a70acf4b9975e39bbb3f511de"


class BorradoHistorico(unittest.TestCase):
    def test_borrado_en_copia(self):
        with tempfile.TemporaryDirectory() as tmp:
            carpeta = Path(tmp)
            # La versión revisada crea todos.db junto a app.py al importarse.
            fuente = subprocess.check_output(["git", "show", REV + ":app.py"], cwd=ROOT)
            (carpeta / "app.py").write_bytes(fuente)
            subprocess.run([sys.executable, "-c", "import app"], cwd=carpeta, check=True)
            original = carpeta / "todos.db"
            with sqlite3.connect(original) as db:
                db.execute("INSERT INTO usuarios(id,email,password_hash) VALUES(1,'a@example.org','x')")
                db.executemany("INSERT INTO asignaturas(id,usuario_id,nombre) VALUES(?,1,?)",
                               [(1, "Historia"), (2, "Biología")])
                db.executemany("""INSERT INTO tareas_planificadas
                    (usuario_id,titulo,tipo,fecha_limite,minutos_estimados,asignatura_id)
                    VALUES(1,?,?, '2030-01-01',30,?)""",
                    [(tipo, tipo, materia) for materia in (1, 2)
                     for tipo in ("tarea", "entrega", "examen") if (materia, tipo) != (1, "examen")])
            db.close()
            copia = carpeta / "copia.db"
            shutil.copyfile(original, copia)
            os.environ["PLANIFICADOR_DATABASE"] = str(copia)
            sys.path.insert(0, str(ROOT))
            import app
            from backend.db import get_database_path

            self.assertEqual(Path(get_database_path()).resolve(), copia.resolve())
            app.app.config.update(TESTING=True, SECRET_KEY="prueba-local")
            cliente = app.app.test_client()
            with cliente.session_transaction() as sesion:
                sesion["usuario_id"] = 1
            with sqlite3.connect(copia) as db:
                def filas(tabla):
                    return db.execute(f"SELECT * FROM {tabla} ORDER BY id").fetchall()

                antes = filas("asignaturas"), filas("tareas_planificadas")
                self.assertEqual(cliente.delete("/api/asignaturas/2").status_code, 409)
                self.assertEqual((filas("asignaturas"), filas("tareas_planificadas")), antes)
                self.assertEqual(cliente.delete("/api/asignaturas/1").status_code, 200)
                self.assertEqual(filas("asignaturas"), antes[0][1:])
                self.assertEqual(db.execute(
                    "SELECT id, tipo, asignatura_id FROM tareas_planificadas ORDER BY id"
                ).fetchall(), [(1, "tarea", None), (2, "entrega", None),
                               (3, "tarea", 2), (4, "entrega", 2), (5, "examen", 2)])
                self.assertEqual(db.execute("PRAGMA foreign_key_check").fetchall(), [])
            db.close()


if __name__ == "__main__":
    unittest.main()
