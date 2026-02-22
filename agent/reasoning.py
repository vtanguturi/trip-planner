"""
Agent — Reasoning & Matching Engine
=====================================
Input:  list[WishlistItem], list[PolledDataSnapshot], UserProfile
Output: list[TripSuggestion]

Phase 1: LLM reads wishlist + snapshots + profile and returns structured
         TripSuggestion objects as JSON.
"""
from __future__ import annotations

import json
import os
from datetime import date

import anthropic

from models import (
    WishlistItem, PolledDataSnapshot, UserProfile,
    TripSuggestion, TripType, FlightOption, EventSnapshot
)

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

SYSTEM_PROMPT = """You are an expert travel agent AI. You will be given:
1. A user's travel wishlist items
2. Live polled data (flights, weather, events) for each item
3. The user's travel constraints and preferences

Your job is to identify which trips are currently a good match and return ONLY a valid
JSON array of trip suggestions — no explanation, no markdown, no backticks.

Each suggestion must have these fields:
- wishlist_item_id: string (copy exactly from the wishlist item)
- snapshot_id: string (copy exactly from the snapshot)
- title: short catchy title e.g. "Weekend in Lisbon"
- destination: city/region name
- trip_type: one of "sporting_event", "vacation", "day_trip"
- suggested_outbound: ISO date string YYYY-MM-DD
- suggested_return: ISO date string YYYY-MM-DD
- estimated_total_usd: float (best flight price + estimated $150/night accommodation)
- recommended_flight: the best matching FlightOption object from the snapshot, or null
- summary: 2-4 sentences explaining why this trip is a good fit RIGHT NOW
- highlights: array of 2-4 short strings — key reasons to go now (price, weather, event timing)
- weather_note: one sentence about weather, or null
- event: the most relevant EventSnapshot object if applicable, or null

Only suggest trips that fit ALL of the user's hard constraints (budget, flight stops, trip length).
If no trips are a good fit, return an empty array [].
Return ONLY the JSON array."""


def generate_suggestions(
    items: list[WishlistItem],
    snapshots: list[PolledDataSnapshot],
    profile: UserProfile,
) -> list[TripSuggestion]:
    """
    Run the agent reasoning loop.
    Matches snapshots to wishlist items, builds a prompt, calls the LLM,
    and parses the response into TripSuggestion objects.
    """
    if not items or not snapshots:
        return []

    snapshot_map = {str(s.wishlist_item_id): s for s in snapshots}

    # Build context payload for the LLM
    context = _build_context(items, snapshot_map, profile)

    response = client.messages.create(
        model=os.getenv("LLM_MODEL", "claude-opus-4-6"),
        max_tokens=4096,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": context}],
    )

    raw_json = response.content[0].text.strip()

    # Strip accidental markdown fences
    if raw_json.startswith("```"):
        raw_json = raw_json.split("```")[1]
        if raw_json.startswith("json"):
            raw_json = raw_json[4:]

    parsed = json.loads(raw_json)
    return [_dict_to_suggestion(s) for s in parsed]


def _build_context(
    items: list[WishlistItem],
    snapshot_map: dict[str, PolledDataSnapshot],
    profile: UserProfile,
) -> str:
    """Serialize everything into a clean prompt payload."""
    lines = []

    lines.append("=== USER PROFILE ===")
    lines.append(profile.model_dump_json(indent=2))

    lines.append("\n=== TODAY'S DATE ===")
    lines.append(date.today().isoformat())

    lines.append("\n=== WISHLIST ITEMS + LIVE DATA ===")
    for item in items:
        snapshot = snapshot_map.get(str(item.id))
        lines.append(f"\n--- Item: {item.destination} ({item.country}) ---")
        lines.append(f"wishlist_item_id: {item.id}")
        lines.append(f"trip_type: {item.trip_type}")
        lines.append(f"event_name: {item.event_name}")

        if snapshot:
            lines.append(f"snapshot_id: {snapshot.id}")
            lines.append(f"flights: {json.dumps([f.model_dump(mode='json') for f in snapshot.flights], indent=2)}")
            lines.append(f"weather: {snapshot.weather.model_dump_json(indent=2) if snapshot.weather else 'null'}")
            lines.append(f"events: {json.dumps([e.model_dump(mode='json') for e in snapshot.events], indent=2)}")
            if snapshot.raw_errors:
                lines.append(f"polling_errors: {snapshot.raw_errors}")
        else:
            lines.append("snapshot: none available yet")

    return "\n".join(lines)


def _dict_to_suggestion(d: dict) -> TripSuggestion:
    """Convert a raw dict from LLM JSON into a TripSuggestion."""
    from datetime import date as date_type

    flight = FlightOption(**d["recommended_flight"]) if d.get("recommended_flight") else None
    event  = EventSnapshot(**d["event"]) if d.get("event") else None

    return TripSuggestion(
        wishlist_item_id=d["wishlist_item_id"],
        snapshot_id=d["snapshot_id"],
        title=d["title"],
        destination=d["destination"],
        trip_type=TripType(d["trip_type"]),
        suggested_outbound=date_type.fromisoformat(d["suggested_outbound"]),
        suggested_return=date_type.fromisoformat(d["suggested_return"]),
        estimated_total_usd=float(d["estimated_total_usd"]),
        recommended_flight=flight,
        summary=d["summary"],
        highlights=d.get("highlights", []),
        weather_note=d.get("weather_note"),
        event=event,
    )
