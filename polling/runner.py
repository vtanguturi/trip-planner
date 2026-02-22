"""
Polling — Runner
=================
Orchestrates all three fetchers for a given wishlist item
and returns a single PolledDataSnapshot.

Contract: poll_item(item, profile) -> PolledDataSnapshot
"""
from __future__ import annotations

from datetime import date

from models import WishlistItem, UserProfile, PolledDataSnapshot
from polling.flights import fetch_flights
from polling.weather import fetch_weather
from polling.events import fetch_events


def poll_item(item: WishlistItem, profile: UserProfile) -> PolledDataSnapshot:
    """
    Run all three fetchers for a wishlist item.
    Errors in individual fetchers are caught and recorded non-fatally
    so one broken integration doesn't block the others.
    """
    errors: list[str] = []

    # Flights
    try:
        flights = fetch_flights(item, profile)
    except Exception as e:
        flights = []
        errors.append(f"flights: {str(e)}")

    # Weather — use event month if known, else next month
    try:
        travel_month = (
            item.event_date_start.month
            if item.event_date_start
            else _next_preferred_month(profile)
        )
        weather = fetch_weather(item, travel_month)
    except Exception as e:
        weather = None
        errors.append(f"weather: {str(e)}")

    # Events
    try:
        events = fetch_events(item)
    except Exception as e:
        events = []
        errors.append(f"events: {str(e)}")

    return PolledDataSnapshot(
        wishlist_item_id=item.id,
        flights=flights,
        weather=weather,
        events=events,
        raw_errors=errors,
    )


def poll_all(items: list[WishlistItem], profile: UserProfile) -> list[PolledDataSnapshot]:
    """Poll all active wishlist items and return their snapshots."""
    return [poll_item(item, profile) for item in items]


def _next_preferred_month(profile: UserProfile) -> int:
    """
    Returns the next preferred travel month from the user profile,
    or the current month if no preference is set.
    """
    today = date.today()
    if not profile.preferred_travel_months:
        return today.month

    for m in profile.preferred_travel_months:
        if m >= today.month:
            return m

    # wrap around to next year
    return profile.preferred_travel_months[0]
