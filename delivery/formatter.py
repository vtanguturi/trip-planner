"""
Delivery — Suggestion Formatter
=================================
Serializes TripSuggestion objects into frontend-ready dicts.
Thin layer — Pydantic handles most of this, but this is the
place to add any presentation-level transformations.
"""
from __future__ import annotations
from models import TripSuggestion


def format_suggestions(suggestions: list[TripSuggestion]) -> list[dict]:
    return [s.model_dump(mode="json") for s in suggestions]
