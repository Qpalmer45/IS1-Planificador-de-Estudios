"""Run the backend test suite against an isolated SQLite database."""
import os
from pathlib import Path
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    with tempfile.TemporaryDirectory(prefix="planificador-tests-") as temp_dir:
        database_path = Path(temp_dir) / "test.db"
        os.environ["PLANIFICADOR_DATABASE"] = str(database_path)

        suite = unittest.defaultTestLoader.discover(
            start_dir=str(ROOT / "tests"),
            pattern="test_*.py",
            top_level_dir=str(ROOT),
        )

        from backend.db import get_database_path

        if Path(get_database_path()).resolve() != database_path.resolve():
            print(
                "La aplicación no está usando la base SQLite temporal de pruebas.",
                file=sys.stderr,
            )
            return 2

        result = unittest.TextTestRunner(verbosity=2).run(suite)
        return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
