"""
Agent — Suggestion Store
=========================
Persists and retrieves TripSuggestions from the DB.
"""
from __future__ import annotations

import json
from datetime import date

from sqlalchemy.orm import Session

from db.models import TripSuggestionORM
from models import TripSuggestion, TripType, FlightOption, EventSnapshot, SuggestionStatus, UserFeedback, FeedbackStatus


def save_suggestions(suggestions: list[TripSuggestion], db: Session) -> None:
    for s in suggestions:
        db.add(TripSuggestionORM(
            id=str(s.id),
            wishlist_item_id=str(s.wishlist_item_id),
            snapshot_id=str(s.snapshot_id),
            generated_at=s.generated_at,
            title=s.title,
            destination=s.destination,
            trip_type=s.trip_type.value,
            suggested_outbound=s.suggested_outbound.isoformat(),
            suggested_return=s.suggested_return.isoformat(),
            estimated_total_usd=s.estimated_total_usd,
            recommended_flight_json=s.recommended_flight.model_dump_json() if s.recommended_flight else None,
            summary=s.summary,
            highlights_json=json.dumps(s.highlights),
            weather_note=s.weather_note,
            event_json=s.event.model_dump_json() if s.event else None,
            status=s.status.value,
        ))
    db.commit()


def load_suggestions(db: Session, status: str | None = None) -> list[TripSuggestion]:
    query = db.query(TripSuggestionORM)
    if status:
        query = query.filter(TripSuggestionORM.status == status)
    rows = query.order_by(TripSuggestionORM.generated_at.desc()).all()
    return [_orm_to_pydantic(row) for row in rows]


def update_suggestion_status(suggestion_id: str, status: str, db: Session) -> None:
    row = db.query(TripSuggestionORM).filter(TripSuggestionORM.id == suggestion_id).first()
    if row:
        row.status = status
        db.commit()


def _orm_to_pydantic(row: TripSuggestionORM) -> TripSuggestion:
    flight = FlightOption(**json.loads(row.recommended_flight_json)) if row.recommended_flight_json else None
    event  = EventSnapshot(**json.loads(row.event_json)) if row.event_json else None

    feedback = None
    if row.feedback:
        feedback = UserFeedback(
            id=row.feedback.id,
            suggestion_id=row.feedback.suggestion_id,
            status=FeedbackStatus(row.feedback.status),
            submitted_at=row.feedback.submitted_at,
            user_note=row.feedback.user_note,
        )

    return TripSuggestion(
        id=row.id,
        wishlist_item_id=row.wishlist_item_id,
        snapshot_id=row.snapshot_id,
        generated_at=row.generated_at,
        title=row.title,
        destination=row.destination,
        trip_type=TripType(row.trip_type),
        suggested_outbound=date.fromisoformat(row.suggested_outbound),
        suggested_return=date.fromisoformat(row.suggested_return),
        estimated_total_usd=row.estimated_total_usd,
        recommended_flight=flight,
        summary=row.summary,
        highlights=json.loads(row.highlights_json or "[]"),
        weather_note=row.weather_note,
        event=event,
        status=SuggestionStatus(row.status),
        feedback=feedback,
    )
