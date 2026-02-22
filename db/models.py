"""
DB — ORM Table Definitions
============================
SQLAlchemy ORM models that mirror the Pydantic schemas.
Kept separate from Pydantic models intentionally — ORM concerns
(table names, indexes, relationships) live here only.
"""
from sqlalchemy import Column, String, Float, Boolean, Integer, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from db.base import Base


class WishlistItemORM(Base):
    __tablename__ = "wishlist_items"

    id           = Column(String, primary_key=True)
    raw_input    = Column(Text, nullable=False)
    destination  = Column(String, nullable=False)
    country      = Column(String, nullable=False)
    iata_code    = Column(String, nullable=True)
    trip_type    = Column(String, nullable=True)
    event_name   = Column(String, nullable=True)
    event_date_start = Column(String, nullable=True)   # stored as ISO date string
    event_date_end   = Column(String, nullable=True)
    notes        = Column(Text, nullable=True)
    created_at   = Column(DateTime, default=datetime.utcnow)
    active       = Column(Boolean, default=True)

    snapshots    = relationship("PolledDataSnapshotORM", back_populates="wishlist_item")


class PolledDataSnapshotORM(Base):
    __tablename__ = "polled_data_snapshots"

    id               = Column(String, primary_key=True)
    wishlist_item_id = Column(String, ForeignKey("wishlist_items.id"), nullable=False)
    polled_at        = Column(DateTime, default=datetime.utcnow)
    flights_json     = Column(Text, nullable=True)   # JSON serialized list[FlightOption]
    weather_json     = Column(Text, nullable=True)   # JSON serialized WeatherSnapshot
    events_json      = Column(Text, nullable=True)   # JSON serialized list[EventSnapshot]
    raw_errors       = Column(Text, nullable=True)   # JSON serialized list[str]

    wishlist_item    = relationship("WishlistItemORM", back_populates="snapshots")
    suggestions      = relationship("TripSuggestionORM", back_populates="snapshot")


class TripSuggestionORM(Base):
    __tablename__ = "trip_suggestions"

    id                   = Column(String, primary_key=True)
    wishlist_item_id     = Column(String, ForeignKey("wishlist_items.id"), nullable=False)
    snapshot_id          = Column(String, ForeignKey("polled_data_snapshots.id"), nullable=False)
    generated_at         = Column(DateTime, default=datetime.utcnow)
    title                = Column(String, nullable=False)
    destination          = Column(String, nullable=False)
    trip_type            = Column(String, nullable=False)
    suggested_outbound   = Column(String, nullable=False)   # ISO date string
    suggested_return     = Column(String, nullable=False)
    estimated_total_usd  = Column(Float, nullable=False)
    recommended_flight_json = Column(Text, nullable=True)
    summary              = Column(Text, nullable=False)
    highlights_json      = Column(Text, nullable=True)      # JSON list[str]
    weather_note         = Column(Text, nullable=True)
    event_json           = Column(Text, nullable=True)
    status               = Column(String, default="pending")

    snapshot             = relationship("PolledDataSnapshotORM", back_populates="suggestions")
    feedback             = relationship("UserFeedbackORM", back_populates="suggestion", uselist=False)


class UserFeedbackORM(Base):
    __tablename__ = "user_feedback"

    id            = Column(String, primary_key=True)
    suggestion_id = Column(String, ForeignKey("trip_suggestions.id"), nullable=False)
    status        = Column(String, nullable=False)
    submitted_at  = Column(DateTime, default=datetime.utcnow)
    user_note     = Column(Text, nullable=True)

    suggestion    = relationship("TripSuggestionORM", back_populates="feedback")
