"""
Polling — Weather Fetcher
==========================
Input:  WishlistItem, travel month (int 1-12)
Output: WeatherSnapshot

Phase 1: Returns stubbed data.
Phase 2: Swap _fetch_stub() for _fetch_openweather() — contract stays identical.
"""
from __future__ import annotations

import os

from models import WishlistItem, WeatherSnapshot, WeatherRating

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "")


def fetch_weather(item: WishlistItem, month: int) -> WeatherSnapshot:
    if OPENWEATHER_API_KEY:
        return _fetch_openweather(item, month)
    return _fetch_stub(item, month)


# ---------------------------------------------------------------------------
# Stub
# ---------------------------------------------------------------------------

def _fetch_stub(item: WishlistItem, month: int) -> WeatherSnapshot:
    """Returns a generic reasonable weather snapshot for dev."""
    return WeatherSnapshot(
        month=month,
        avg_high_f=72.0,
        avg_low_f=58.0,
        avg_rain_days=5,
        rating=WeatherRating.GREAT,
        summary=f"Typically pleasant weather in {item.destination} during this month.",
    )


# ---------------------------------------------------------------------------
# Real — OpenWeatherMap (Phase 2 integration point)
# ---------------------------------------------------------------------------

def _fetch_openweather(item: WishlistItem, month: int) -> WeatherSnapshot:
    """
    TODO: implement OpenWeatherMap climate data fetch.

    Docs: https://openweathermap.org/api/statistics-api

    Steps:
    1. GET https://history.openweathermap.org/data/2.5/aggregated/month
         with params: lat, lon (resolve from item.destination), month, appid
    2. Map response → WeatherSnapshot
    3. Derive WeatherRating from avg_high_f and avg_rain_days
    """
    raise NotImplementedError("OpenWeatherMap integration not yet implemented.")
