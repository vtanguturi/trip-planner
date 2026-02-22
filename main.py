"""
Main — Local Orchestrator
==========================
Starts the FastAPI server and background polling scheduler together.
Run with: python main.py
"""
import uvicorn
from api.main import app
from delivery.scheduler import start_scheduler
from polling.runner import poll_item


def polling_job():
    """Called by scheduler on each interval."""
    # TODO: load all active wishlist items + user profile, run poll_item for each
    print("Polling job triggered...")


if __name__ == "__main__":
    start_scheduler(polling_job)
    uvicorn.run("api.main:app", host="0.0.0.0", port=8000, reload=True)
