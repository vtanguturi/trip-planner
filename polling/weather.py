"""
Polling — Weather Fetcher
=========================
Input:  WishlistItem, travel month (int)
Output: WeatherSnapshot

Contract: fetch_weather(item, month) -> WeatherSnapshot
"""
from models import WishlistItem, WeatherSnapshot


def fetch_weather(item: WishlistItem, month: int) -> WeatherSnapshot:
    # TODO: integrate weather API (e.g. OpenWeatherMap)
    raise NotImplementedError
