"""find("Kolkata") gives the place on the map: {"latitude": 22.5626, "longitude": 88.363}. A ready file.
The weather service wants numbers, not names. Places and weather come from Open-Meteo.com, free, without a key."""
import requests


def find(name):
    for last in (False, False, True):                                        # the free service is slow now and then: three tries
        try:
            answer = requests.get("https://geocoding-api.open-meteo.com/v1/search", {"name": name, "count": 1}, timeout=12)
            answer.raise_for_status()
            break
        except requests.RequestException:
            if last:
                raise SystemExit("No internet, or the weather service does not answer. Try again in a minute.") from None
    found = answer.json().get("results")
    if not found:
        raise SystemExit(f"There is no place with the name {name!r}. Write it in English, without the country.")
    return {"latitude": round(found[0]["latitude"], 4), "longitude": round(found[0]["longitude"], 4)}


if __name__ == "__main__":
    import sys
    print(find(" ".join(sys.argv[1:]) or "Kolkata"))
