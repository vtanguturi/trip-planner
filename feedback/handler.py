"""
Feedback — User Feedback Handler
==================================
Input:  suggestion_id (UUID), FeedbackStatus, optional note
Output: UserFeedback (persisted to DB)

Contract: submit_feedback(suggestion_id, status, note) -> UserFeedback
"""
from uuid import UUID
from models import FeedbackStatus, UserFeedback


def submit_feedback(
    suggestion_id: UUID,
    status: FeedbackStatus,
    note: str | None = None,
) -> UserFeedback:
    # TODO: create UserFeedback, persist to DB, update UserProfile signals
    raise NotImplementedError
