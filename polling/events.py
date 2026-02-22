"""
Polling — Event Fetcher
========================
Input:  WishlistItem
Output: list[EventSnapshot]

Phase 1: Returns stubbed data if item has an event_name.
Phase 2: Swap _fetch_stub() for _fetch_ticketmaster() — contract stays identical.
"""
from __future__ import annotations

import os
from datetime import date, timedelta

from models import WishlistItem, EventSnapshot, TripType

TICKETMASTER_API_KEY = os.getenv("TICKETMASTER_API_KEY", "")


def fetch_events(item: WishlistItem) -> list[EventSnapshot]:
    if not item.event_name and item.trip_type != TripType.SPORTING_EVENT:
        return []

    if TICKETMASTER_API_KEY:
        return _fetch_ticketmaster(item)
    return _fetch_stub(item)


# ---------------------------------------------------------------------------
# Stub
# ---------------------------------------------------------------------------

def _fetch_stub(item: WishlistItem) -> list[EventSnapshot]:
    """Returns a stub event based on the wishlist item's event_name."""
    if not item.event_name:
        return []

    start = item.event_date_start or (date.today() + timedelta(days=60))

    return [
        EventSnapshot(
            event_name=item.event_name,
            event_type=item.trip_type or TripType.SPORTING_EVENT,
            start_date=start,
            end_date=item.event_date_end or (start + timedelta(days=2)),
            venue=f"{item.destination} Venue",
            ticket_url=None,
            estimated_ticket_price_usd=150.0,
        )
    ]


# ---------------------------------------------------------------------------
# Real — Ticketmaster (Phase 2 integration point)
# ---------------------------------------------------------------------------

def _fetch_ticketmaster(item: WishlistItem) -> list[EventSnapshot]:
    """
    TODO: implement Ticketmaster Discovery API.

    Docs: https://developer.ticketmaster.com/products-and-docs/apis/discovery-api/v2/

    Steps:
    1. GET https://app.ticketmaster.com/discovery/v2/events.json with params:
         keyword=item.event_name
         city=item.destination
         countryCode=<ISO 2-letter from item.country>
         apikey=TICKETMASTER_API_KEY
    2. Map response _embedded.events[] → list[EventSnapshot]
    """
    raise NotImplementedError("Ticketmaster integration not yet implemented.")
