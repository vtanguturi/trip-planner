"""
Ingestion — Wishlist Parser
============================
Input:  raw string of bullet-point wishlist items from the user
Output: list[WishlistItem]

Uses an LLM to parse loosely structured text into normalized WishlistItem objects.
"""
from __future__ import annotations

import json
import os

import anthropic

from models import WishlistItem

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

SYSTEM_PROMPT = """You are a travel data parser. The user will give you a bullet-point list of
travel ideas. Your job is to extract structured data from each item and return ONLY a valid
JSON array — no explanation, no markdown, no backticks.

Each item in the array must have these fields:
- raw_input: the original text exactly as written
- destination: normalized city or region name (e.g. "Lisbon", "Amalfi Coast")
- country: full country name (e.g. "Portugal", "Italy")
- iata_code: nearest major airport IATA code if you can confidently determine it, else null
- trip_type: one of "sporting_event", "vacation", "day_trip", or null if ambiguous
- event_name: specific event name if mentioned (e.g. "F1 Monaco Grand Prix"), else null
- event_date_start: ISO date string (YYYY-MM-DD) if a date is mentioned, else null
- event_date_end: ISO date string if an end date is mentioned, else null
- notes: any extra context worth preserving, else null

Return ONLY the JSON array. Example:
[
  {
    "raw_input": "- F1 race in Monaco in May",
    "destination": "Monaco",
    "country": "Monaco",
    "iata_code": "NCE",
    "trip_type": "sporting_event",
    "event_name": "F1 Monaco Grand Prix",
    "event_date_start": null,
    "event_date_end": null,
    "notes": "User specified May"
  }
]"""


def parse_wishlist(raw_text: str) -> list[WishlistItem]:
    """
    Parse raw bullet-point wishlist text into a list of WishlistItem objects.
    Calls the LLM to normalize and structure the input.
    """
    response = client.messages.create(
        model=os.getenv("LLM_MODEL", "claude-opus-4-6"),
        max_tokens=2048,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": raw_text}],
    )

    raw_json = response.content[0].text.strip()

    # Strip accidental markdown fences if present
    if raw_json.startswith("```"):
        raw_json = raw_json.split("```")[1]
        if raw_json.startswith("json"):
            raw_json = raw_json[4:]

    parsed = json.loads(raw_json)
    return [WishlistItem(**item) for item in parsed]
