"""
DB — Connection Base
=====================
Abstracts the DB connection so swapping SQLite → Postgres (Phase 2)
requires changing only this file and setting DATABASE_URL in the environment.
"""
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./trip_planner.db")

engine = create_engine(
    DATABASE_URL,
    # connect_args only needed for SQLite (allows multi-threaded access)
    connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """FastAPI dependency — yields a DB session and closes it after the request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
