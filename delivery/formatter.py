"""
Delivery — Suggestion Formatter
================================
Input:  list[TripSuggestion]
Output: formatted output (terminal or API response payload)

Contract: format_suggestions(suggestions) -> list[dict]
"""
from models import TripSuggestion


def format_suggestions(suggestions: list[TripSuggestion]) -> list[dict]:
    # TODO: serialize suggestions into frontend-ready dicts
    raise NotImplementedError
