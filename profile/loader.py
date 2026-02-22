"""
User Profile — Loader
======================
Handles loading and saving the UserProfile from a local JSON file.

The profile lives at the path set by USER_PROFILE_PATH in the environment.
Defaults to ./data/user_profile.json

This is intentionally file-based for Phase 1 (local).
Phase 2: swap load/save to read/write from DB instead.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

from models import UserProfile

PROFILE_PATH = Path(os.getenv("USER_PROFILE_PATH", "./data/user_profile.json"))


def load_profile() -> UserProfile:
    """
    Load the UserProfile from disk.
    If no profile file exists, returns the default profile and saves it.
    """
    if not PROFILE_PATH.exists():
        profile = _default_profile()
        save_profile(profile)
        return profile

    with open(PROFILE_PATH, "r") as f:
        data = json.load(f)

    return UserProfile(**data)


def save_profile(profile: UserProfile) -> None:
    """
    Persist the UserProfile to disk.
    Creates the data/ directory if it doesn't exist.
    """
    PROFILE_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(PROFILE_PATH, "w") as f:
        f.write(profile.model_dump_json(indent=2))


def update_profile(updates: dict) -> UserProfile:
    """
    Load the current profile, apply a partial update dict, save, and return.
    Only keys present in updates are changed — everything else is preserved.
    """
    profile = load_profile()
    updated_data = profile.model_dump()
    updated_data.update(updates)
    new_profile = UserProfile(**updated_data)
    save_profile(new_profile)
    return new_profile


def _default_profile() -> UserProfile:
    """
    Sensible defaults for first-time setup.
    User should update these via the frontend profile form.
    """
    return UserProfile(
        departure_airport="JFK",
        budget_usd=2000.0,
    )
