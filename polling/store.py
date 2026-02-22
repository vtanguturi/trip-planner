"""
Polling — Snapshot Store
=========================
Persists and retrieves PolledDataSnapshots from the DB.
"""
from __future__ import annotations

import json

from sqlalchemy.orm import Session

from db.models import PolledDataSnapshotORM
from models import PolledDataSnapshot, FlightOption, WeatherSnapshot, EventSnapshot


def save_snapshot(snapshot: PolledDataSnapshot, db: Session) -> None:
    db.add(PolledDataSnapshotORM(
        id=str(snapshot.id),
        wishlist_item_id=str(snapshot.wishlist_item_id),
        polled_at=snapshot.polled_at,
        flights_json=json.dumps([f.model_dump(mode="json") for f in snapshot.flights]),
        weather_json=snapshot.weather.model_dump_json() if snapshot.weather else None,
        events_json=json.dumps([e.model_dump(mode="json") for e in snapshot.events]),
        raw_errors=json.dumps(snapshot.raw_errors),
    ))
    db.commit()


def load_latest_snapshots(db: Session) -> list[PolledDataSnapshot]:
    """Load the most recent snapshot per wishlist item."""
    from sqlalchemy import func
    subq = (
        db.query(
            PolledDataSnapshotORM.wishlist_item_id,
            func.max(PolledDataSnapshotORM.polled_at).label("latest"),
        )
        .group_by(PolledDataSnapshotORM.wishlist_item_id)
        .subquery()
    )
    rows = (
        db.query(PolledDataSnapshotORM)
        .join(subq, (PolledDataSnapshotORM.wishlist_item_id == subq.c.wishlist_item_id) &
                    (PolledDataSnapshotORM.polled_at == subq.c.latest))
        .all()
    )
    return [_orm_to_pydantic(row) for row in rows]


def _orm_to_pydantic(row: PolledDataSnapshotORM) -> PolledDataSnapshot:
    flights = [FlightOption(**f) for f in json.loads(row.flights_json or "[]")]
    weather = WeatherSnapshot(**json.loads(row.weather_json)) if row.weather_json else None
    events  = [EventSnapshot(**e) for e in json.loads(row.events_json or "[]")]
    errors  = json.loads(row.raw_errors or "[]")

    return PolledDataSnapshot(
        id=row.id,
        wishlist_item_id=row.wishlist_item_id,
        polled_at=row.polled_at,
        flights=flights,
        weather=weather,
        events=events,
        raw_errors=errors,
    )
