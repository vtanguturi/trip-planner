"""
Polling — Runner
================
Orchestrates all three fetchers for a given wishlist item
and returns a single PolledDataSnapshot.

Contract: poll_item(item, profile) -> PolledDataSnapshot
"""
from models import WishlistItem, UserProfile, PolledDataSnapshot


def poll_item(item: WishlistItem, profile: UserProfile) -> PolledDataSnapshot:
    # TODO: call fetch_flights, fetch_weather, fetch_events
    # Collect errors non-fatally into snapshot.raw_errors
    raise NotImplementedError
