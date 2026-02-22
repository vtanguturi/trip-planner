"""
API Routes — /wishlist
=======================
POST /wishlist          → submit raw bullet text, parse + save, return WishlistItems
GET  /wishlist          → return all active wishlist items
DELETE /wishlist/{id}   → soft-delete a wishlist item
"""
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from db import get_db
from ingestion import parse_wishlist, save_wishlist_items, load_wishlist_items, deactivate_wishlist_item
from models import WishlistItem

router = APIRouter()


class WishlistSubmission(BaseModel):
    raw_text: str


@router.post("/", response_model=list[WishlistItem])
def submit_wishlist(body: WishlistSubmission, db: Session = Depends(get_db)):
    """
    Parse raw bullet-point text into WishlistItems and persist them.
    Returns the full list of newly parsed items.
    """
    try:
        items = parse_wishlist(body.raw_text)
    except Exception as e:
        raise HTTPException(status_code=422, detail=f"Parsing failed: {str(e)}")

    save_wishlist_items(items, db)
    return items


@router.get("/", response_model=list[WishlistItem])
def get_wishlist(db: Session = Depends(get_db)):
    """Return all active wishlist items."""
    return load_wishlist_items(db)


@router.delete("/{item_id}", status_code=204)
def delete_wishlist_item(item_id: str, db: Session = Depends(get_db)):
    """Soft-delete a wishlist item by ID."""
    deactivate_wishlist_item(item_id, db)
