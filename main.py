"""
Main — Local Orchestrator
==========================
Initializes the DB, starts the FastAPI server and background polling
scheduler together.

Run with: python main.py
"""
import uvicorn
from db.init_db import init_db
from delivery.scheduler import start_scheduler
from polling.runner import poll_item


def polling_job():
    """Called by the scheduler on each interval."""
    # TODO: load all active wishlist items + user profile, run poll_item for each
    print("⏰ Polling job triggered...")


if __name__ == "__main__":
    print("🗄️  Initializing database...")
    init_db()

    print("⏰ Starting scheduler...")
    start_scheduler(polling_job)

    print("🚀 Starting API server at http://localhost:8000")
    uvicorn.run("api.main:app", host="0.0.0.0", port=8000, reload=True)
