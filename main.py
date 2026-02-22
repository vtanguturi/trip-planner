"""
Main — Local Orchestrator
==========================
Initializes the DB, starts the background polling + agent scheduler,
then starts the FastAPI server.

Run with: python main.py
"""
import uvicorn
from db.init_db import init_db
from db.base import SessionLocal
from delivery.scheduler import start_scheduler


def polling_job():
    """
    Full pipeline job: poll all wishlist items → run agent → save suggestions.
    Called by the scheduler on each interval and once on startup.
    """
    from ingestion.store import load_wishlist_items
    from polling.runner import poll_all
    from polling.store import save_snapshot
    from agent.reasoning import generate_suggestions
    from agent.store import save_suggestions
    from profile.loader import load_profile

    print("⏰ Polling + reasoning job triggered...")
    db = SessionLocal()
    try:
        profile     = load_profile()
        items       = load_wishlist_items(db)
        if not items:
            print("  No wishlist items yet — skipping.")
            return

        snapshots   = poll_all(items, profile)
        for snapshot in snapshots:
            save_snapshot(snapshot, db)

        suggestions = generate_suggestions(items, snapshots, profile)
        save_suggestions(suggestions, db)
        print(f"  ✅ {len(suggestions)} suggestions generated.")
    except Exception as e:
        print(f"  ❌ Job failed: {e}")
    finally:
        db.close()


if __name__ == "__main__":
    print("🗄️  Initializing database...")
    init_db()

    print("⏰ Starting scheduler...")
    start_scheduler(polling_job)

    print("🚀 Starting API server → http://localhost:8000")
    print("📖 API docs         → http://localhost:8000/docs")
    uvicorn.run("api.main:app", host="0.0.0.0", port=8000, reload=True)
