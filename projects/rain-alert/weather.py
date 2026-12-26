"""Free weather data from Open-Meteo (no API key), and one question: when will it rain?"""
from datetime import datetime, timedelta, timezone

import requests

GEO = "https://geocoding-api.open-meteo.com/v1/search"
API = "https://api.open-meteo.com/v1/forecast"


def find_city(name):
    """City name → {name, country, latitude, longitude}, or None if there is no such place."""
    r = requests.get(GEO, params={"name": name, "count": 1}, timeout=15)
    r.raise_for_status()
    results = r.json().get("results")
    return results[0] if results else None


def get_forecast(lat, lon):
    r = requests.get(API, timeout=15, params={
        "latitude": lat, "longitude": lon, "current": "temperature_2m",
        "hourly": "precipitation_probability", "forecast_days": 2,
        "timezone": "auto"})                          # without this, every time is in GMT
    r.raise_for_status()
    return r.json()


def local_now(data):
    """The time in that city, wherever this code is running."""
    utc = datetime.now(timezone.utc).replace(tzinfo=None)
    return utc + timedelta(seconds=data["utc_offset_seconds"])


def rain_windows(data, now, hours=12, limit=60):
    """Rainy periods in the next `hours`: a list of (start, end, highest chance %)."""
    windows = []
    for text, chance in zip(data["hourly"]["time"], data["hourly"]["precipitation_probability"]):
        end = datetime.fromisoformat(text)            # each value covers the hour before this time
        start = end - timedelta(hours=1)
        if end <= now or start >= now + timedelta(hours=hours) or (chance or 0) < limit:
            continue
        if windows and windows[-1][1] == start:       # joins on to the previous rainy hour
            windows[-1] = (windows[-1][0], end, max(windows[-1][2], chance))
        else:
            windows.append((start, end, chance))
    return windows


def message(city, windows):
    clock = lambda t: t.strftime("%I %p").lstrip("0")
    lines = [f"{clock(a)} to {clock(b)}: {p}% chance" for a, b, p in windows]
    return f"☔ Rain likely in {city} in the next 12 hours\n" + "\n".join(lines) + "\nTake an umbrella!"
