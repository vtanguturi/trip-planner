"""
DB — Connection Base
=====================
Abstracts the DB connection so swapping SQLite → Postgres (Phase 2)
requires changing only this file.

Reads DATABASE_URL from environment. Defaults to local SQLite.
"""
import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./trip_planner.db")

# TODO: initialize SQLAlchemy engine + session factory here
