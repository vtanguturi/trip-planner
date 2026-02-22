"""
API Routes — /polling
======================
POST /api/polling/run  → manually trigger a full poll cycle (dev tool)
GET  /api/polling/status → return latest snapshot summary per wishlist item
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from db import get_db
from ingestion.store import load_wishlist_items
from polling.runner import poll_all
from polling.store import save_snapshot, load_latest_snapshots
from profile.loader import load_profile
from models import PolledDataSnapshot

router = APIRouter()


@router.post("/run", response_model=list[PolledDataSnapshot])
def run_polling(db: Session = Depends(get_db)):
    """
    Manually trigger a full polling cycle for all active wishlist items.
    Useful during development and for the frontend 'Refresh' button.
    """
    profile = load_profile()
    items   = load_wishlist_items(db)

    snapshots = poll_all(items, profile)
    for snapshot in snapshots:
        save_snapshot(snapshot, db)

    return snapshots


@router.get("/status", response_model=list[PolledDataSnapshot])
def polling_status(db: Session = Depends(get_db)):
    """Return the latest snapshot for each wishlist item."""
    return load_latest_snapshots(db)
