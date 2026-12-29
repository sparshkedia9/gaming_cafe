"""Create the project database if it does not exist yet.

Run from the project root:  venv\\Scripts\\python scripts\\create_db.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from sqlalchemy import create_engine, text  # noqa: E402

from app.config import get_settings  # noqa: E402


def main() -> None:
    settings = get_settings()
    engine = create_engine(settings.database_url("postgres"), isolation_level="AUTOCOMMIT")
    with engine.connect() as conn:
        exists = conn.execute(
            text("SELECT 1 FROM pg_database WHERE datname = :name"), {"name": settings.db_name}
        ).scalar()
        if exists:
            print(f'Database "{settings.db_name}" already exists.')
            return
        quoted = conn.dialect.identifier_preparer.quote(settings.db_name)
        conn.execute(text(f"CREATE DATABASE {quoted}"))
        print(f'Created database "{settings.db_name}".')


if __name__ == "__main__":
    main()
