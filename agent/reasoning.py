"""
Agent — Reasoning & Matching Engine
=====================================
Input:  list[WishlistItem], list[PolledDataSnapshot], UserProfile
Output: list[TripSuggestion]

Contract: generate_suggestions(items, snapshots, profile) -> list[TripSuggestion]
"""
from models import WishlistItem, PolledDataSnapshot, UserProfile, TripSuggestion


def generate_suggestions(
    items: list[WishlistItem],
    snapshots: list[PolledDataSnapshot],
    profile: UserProfile,
) -> list[TripSuggestion]:
    # TODO: build prompt, call LLM, parse response into TripSuggestion list
    raise NotImplementedError
