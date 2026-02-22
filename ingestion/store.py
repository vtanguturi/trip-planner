"""
Ingestion — Wishlist Store
===========================
Persists and retrieves WishlistItems from the DB.
"""
from __future__ import annotations

from sqlalchemy.orm import Session

from db.models import WishlistItemORM
from models import WishlistItem


def save_wishlist_items(items: list[WishlistItem], db: Session) -> None:
    """Insert new wishlist items. Skips duplicates by raw_input."""
    existing_inputs = {row.raw_input for row in db.query(WishlistItemORM.raw_input).all()}

    for item in items:
        if item.raw_input in existing_inputs:
            continue
        db.add(WishlistItemORM(
            id=str(item.id),
            raw_input=item.raw_input,
            destination=item.destination,
            country=item.country,
            iata_code=item.iata_code,
            trip_type=item.trip_type.value if item.trip_type else None,
            event_name=item.event_name,
            event_date_start=item.event_date_start.isoformat() if item.event_date_start else None,
            event_date_end=item.event_date_end.isoformat() if item.event_date_end else None,
            notes=item.notes,
            active=item.active,
        ))

    db.commit()


def load_wishlist_items(db: Session, active_only: bool = True) -> list[WishlistItem]:
    """Load all wishlist items from the DB."""
    query = db.query(WishlistItemORM)
    if active_only:
        query = query.filter(WishlistItemORM.active == True)  # noqa: E712

    rows = query.order_by(WishlistItemORM.created_at.desc()).all()
    return [_orm_to_pydantic(row) for row in rows]


def deactivate_wishlist_item(item_id: str, db: Session) -> None:
    """Soft-delete a wishlist item (sets active=False)."""
    row = db.query(WishlistItemORM).filter(WishlistItemORM.id == item_id).first()
    if row:
        row.active = False
        db.commit()


def _orm_to_pydantic(row: WishlistItemORM) -> WishlistItem:
    from datetime import date
    from models import TripType

    return WishlistItem(
        id=row.id,
        raw_input=row.raw_input,
        destination=row.destination,
        country=row.country,
        iata_code=row.iata_code,
        trip_type=TripType(row.trip_type) if row.trip_type else None,
        event_name=row.event_name,
        event_date_start=date.fromisoformat(row.event_date_start) if row.event_date_start else None,
        event_date_end=date.fromisoformat(row.event_date_end) if row.event_date_end else None,
        notes=row.notes,
        created_at=row.created_at,
        active=row.active,
    )
