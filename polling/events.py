"""
Polling — Event Fetcher
=======================
Input:  WishlistItem
Output: list[EventSnapshot]

Contract: fetch_events(item) -> list[EventSnapshot]
"""
from models import WishlistItem, EventSnapshot


def fetch_events(item: WishlistItem) -> list[EventSnapshot]:
    # TODO: integrate events API (e.g. Ticketmaster, SeatGeek)
    raise NotImplementedError
