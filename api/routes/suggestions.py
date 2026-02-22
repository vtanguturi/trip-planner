"""
API Routes — /suggestions
==========================
GET  /api/suggestions               → list suggestions (filter by status)
POST /api/suggestions/generate      → run agent to generate new suggestions
POST /api/suggestions/{id}/feedback → submit feedback on a suggestion
"""
from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel
from sqlalchemy.orm import Session
from typing import Optional

from db import get_db
from agent.reasoning import generate_suggestions
from agent.store import save_suggestions, load_suggestions
from feedback.handler import submit_feedback
from ingestion.store import load_wishlist_items
from polling.store import load_latest_snapshots
from polling.runner import poll_all
from polling.store import save_snapshot
from profile.loader import load_profile
from models import TripSuggestion, UserFeedback, FeedbackStatus

router = APIRouter()


@router.get("/", response_model=list[TripSuggestion])
def get_suggestions(
    status: Optional[str] = Query(default=None, description="Filter by status: pending, reviewed, expired"),
    db: Session = Depends(get_db),
):
    """Return all suggestions, optionally filtered by status."""
    return load_suggestions(db, status=status)


@router.post("/generate", response_model=list[TripSuggestion])
def generate(db: Session = Depends(get_db)):
    """
    Run a full cycle: poll all wishlist items, run agent reasoning,
    save and return new suggestions.
    """
    profile   = load_profile()
    items     = load_wishlist_items(db)
    snapshots = poll_all(items, profile)

    for snapshot in snapshots:
        save_snapshot(snapshot, db)

    suggestions = generate_suggestions(items, snapshots, profile)
    save_suggestions(suggestions, db)
    return suggestions


class FeedbackBody(BaseModel):
    status: FeedbackStatus
    note: Optional[str] = None


@router.post("/{suggestion_id}/feedback", response_model=UserFeedback)
def post_feedback(
    suggestion_id: str,
    body: FeedbackBody,
    db: Session = Depends(get_db),
):
    """Submit like / pass / save feedback on a suggestion."""
    return submit_feedback(suggestion_id, body.status, db, note=body.note)
