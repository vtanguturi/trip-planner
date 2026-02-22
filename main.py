"""
Main — Local Orchestrator
==========================
Initializes the DB, starts the FastAPI server and background polling
scheduler together.

Run with: python main.py
"""
import uvicorn
from db.init_db import init_db
from db.base import SessionLocal
from delivery.scheduler import start_scheduler


def polling_job():
    """Called by the scheduler on each interval."""
    from ingestion.store import load_wishlist_items
    from polling.runner import poll_all
    from polling.store import save_snapshot
    from profile.loader import load_profile

    print("⏰ Polling job triggered...")
    db = SessionLocal()
    try:
        profile   = load_profile()
        items     = load_wishlist_items(db)
        snapshots = poll_all(items, profile)
        for snapshot in snapshots:
            save_snapshot(snapshot, db)
        print(f"✅ Polled {len(snapshots)} items.")
    finally:
        db.close()


if __name__ == "__main__":
    print("🗄️  Initializing database...")
    init_db()

    print("⏰ Starting scheduler...")
    start_scheduler(polling_job)

    print("🚀 Starting API server at http://localhost:8000")
    uvicorn.run("api.main:app", host="0.0.0.0", port=8000, reload=True)
