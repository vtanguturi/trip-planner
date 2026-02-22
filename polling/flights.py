"""
Polling — Flight Fetcher
========================
Input:  WishlistItem, UserProfile
Output: list[FlightOption]

Contract: fetch_flights(item, profile) -> list[FlightOption]
"""
from models import WishlistItem, UserProfile, FlightOption


def fetch_flights(item: WishlistItem, profile: UserProfile) -> list[FlightOption]:
    # TODO: integrate flights API (e.g. Amadeus, Skyscanner)
    raise NotImplementedError
