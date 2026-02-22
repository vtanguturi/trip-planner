"""
DB — Initializer
=================
Creates all tables if they don't exist.
Run once on startup via main.py, or manually:
  python -c "from db.init_db import init_db; init_db()"
"""
from db.base import Base, engine
from db import models  # noqa: F401 — imported so ORM models are registered


def init_db():
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created.")


if __name__ == "__main__":
    init_db()
