"""
Polling — Flight Fetcher
=========================
Input:  WishlistItem, UserProfile
Output: list[FlightOption]

Phase 1: Returns stubbed data so the rest of the pipeline can run end-to-end.
Phase 2: Swap _fetch_stub() for _fetch_amadeus() — contract stays identical.
"""
from __future__ import annotations

import os
from datetime import date, timedelta

from models import WishlistItem, UserProfile, FlightOption, FlightPreference

AMADEUS_API_KEY    = os.getenv("AMADEUS_API_KEY", "")
AMADEUS_API_SECRET = os.getenv("AMADEUS_API_SECRET", "")


def fetch_flights(item: WishlistItem, profile: UserProfile) -> list[FlightOption]:
    """
    Fetch flight options for a wishlist item filtered by user constraints.
    Returns an empty list if the destination has no IATA code yet.
    """
    if not item.iata_code:
        return []

    if AMADEUS_API_KEY:
        return _fetch_amadeus(item, profile)

    return _fetch_stub(item, profile)


# ---------------------------------------------------------------------------
# Stub — used when no API key is present
# ---------------------------------------------------------------------------

def _fetch_stub(item: WishlistItem, profile: UserProfile) -> list[FlightOption]:
    """Returns realistic-looking fake flight data for local dev."""
    today = date.today()
    outbound = item.event_date_start or (today + timedelta(days=45))
    ret = item.event_date_end or (outbound + timedelta(days=profile.min_trip_days))

    options = [
        FlightOption(
            airline="Delta",
            price_usd=620.0,
            stops=0,
            outbound_date=outbound,
            return_date=ret,
            duration_minutes=480,
            deep_link="https://delta.com",
        ),
        FlightOption(
            airline="United",
            price_usd=540.0,
            stops=1,
            outbound_date=outbound,
            return_date=ret,
            duration_minutes=600,
            deep_link="https://united.com",
        ),
    ]

    return _apply_flight_filters(options, profile)


# ---------------------------------------------------------------------------
# Real — Amadeus API (Phase 2 integration point)
# ---------------------------------------------------------------------------

def _fetch_amadeus(item: WishlistItem, profile: UserProfile) -> list[FlightOption]:
    """
    TODO: implement Amadeus Flight Offers Search API.

    Docs: https://developers.amadeus.com/self-service/category/flights/api-doc/flight-offers-search

    Steps:
    1. POST to https://test.api.amadeus.com/v1/security/oauth2/token to get bearer token
    2. GET https://test.api.amadeus.com/v2/shopping/flight-offers with params:
         originLocationCode=profile.departure_airport
         destinationLocationCode=item.iata_code
         departureDate=<target date>
         returnDate=<target return date>
         adults=1
         max=10
         currencyCode=USD
    3. Map response offers → list[FlightOption]
    4. Apply _apply_flight_filters()
    """
    raise NotImplementedError("Amadeus integration not yet implemented.")


# ---------------------------------------------------------------------------
# Shared filter — applied to both stub and real results
# ---------------------------------------------------------------------------

def _apply_flight_filters(flights: list[FlightOption], profile: UserProfile) -> list[FlightOption]:
    """Filter flights by user's stop preference and budget."""
    filtered = []
    for f in flights:
        if profile.flight_preference == FlightPreference.NONSTOP_ONLY and f.stops > 0:
            continue
        if profile.flight_preference == FlightPreference.MAX_ONE_STOP and f.stops > 1:
            continue
        if f.price_usd > profile.budget_usd:
            continue
        filtered.append(f)

    return sorted(filtered, key=lambda f: f.price_usd)
