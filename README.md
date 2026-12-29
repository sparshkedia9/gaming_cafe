# Gaming Cafe

QR-based session timer, WhatsApp billing and admin dashboard for a gaming cafe.
FastAPI + PostgreSQL + SQLAlchemy, plain HTML/CSS/JS frontend.

## First-time setup

Run these from the project folder in PowerShell.

1. Put your Postgres password in `.env` (the `DB_PASSWORD=` line).
2. Create the database: `venv\Scripts\python scripts\create_db.py`
3. Apply migrations: `venv\Scripts\python -m alembic upgrade head`

## Run

    venv\Scripts\python -m uvicorn app.main:app --reload

- Home page: http://localhost:8000
- API test page: http://localhost:8000/docs

## Tests

    venv\Scripts\python -m pytest

## Layout

- `app/main.py`: FastAPI app and routes
- `app/config.py`: settings read from `.env`
- `app/database.py`: SQLAlchemy engine, session, `Base`
- `app/models.py`: database tables (Phase 1)
- `app/static/`: HTML, CSS, JS
- `alembic/`: database migrations
- `scripts/create_db.py`: creates the database
- `tests/`: pytest tests
