"""
Ingestion — Wishlist Parser
===========================
Input:  raw string of bullet-point wishlist items from the user
Output: list[WishlistItem]

Contract: parse_wishlist(raw_text: str) -> list[WishlistItem]
"""
from models import WishlistItem


def parse_wishlist(raw_text: str) -> list[WishlistItem]:
    # TODO: implement LLM-based parsing
    raise NotImplementedError
