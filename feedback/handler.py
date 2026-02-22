"""
Feedback — User Feedback Handler
===================================
Input:  suggestion_id, FeedbackStatus, optional note
Output: UserFeedback (persisted to DB)

Also updates the suggestion status to "reviewed" and writes
a signal back to the user profile for future agent tuning.
"""
from __future__ import annotations

from uuid import UUID

from sqlalchemy.orm import Session

from db.models import UserFeedbackORM
from models import FeedbackStatus, UserFeedback
from agent.store import update_suggestion_status


def submit_feedback(
    suggestion_id: str,
    status: FeedbackStatus,
    db: Session,
    note: str | None = None,
) -> UserFeedback:
    """
    Persist user feedback for a suggestion and mark the suggestion as reviewed.
    """
    feedback = UserFeedback(
        suggestion_id=suggestion_id,
        status=status,
        user_note=note,
    )

    db.add(UserFeedbackORM(
        id=str(feedback.id),
        suggestion_id=suggestion_id,
        status=status.value,
        submitted_at=feedback.submitted_at,
        user_note=note,
    ))

    update_suggestion_status(suggestion_id, "reviewed", db)
    db.commit()

    return feedback
