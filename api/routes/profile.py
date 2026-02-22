"""
API Routes — /profile
======================
GET   /profile  → returns the current UserProfile
PUT   /profile  → replaces the full UserProfile
PATCH /profile  → partial update (only provided fields are changed)
"""
from fastapi import APIRouter, HTTPException
from pydantic import ValidationError

from models import UserProfile
from profile.loader import load_profile, save_profile, update_profile

router = APIRouter()


@router.get("/", response_model=UserProfile)
def get_profile():
    """Return the current user profile."""
    return load_profile()


@router.put("/", response_model=UserProfile)
def replace_profile(profile: UserProfile):
    """
    Fully replace the user profile.
    Use this when the user submits the profile form with all fields.
    """
    save_profile(profile)
    return profile


@router.patch("/", response_model=UserProfile)
def patch_profile(updates: dict):
    """
    Partially update the user profile.
    Only the fields provided in the request body are updated.
    """
    try:
        return update_profile(updates)
    except (ValidationError, TypeError) as e:
        raise HTTPException(status_code=422, detail=str(e))
