"""Runs every morning on GitHub Actions: if rain is likely today, message me on Telegram."""
import os
import sys

import requests

from weather import find_city, get_forecast, local_now, message, rain_windows


def send_text(token, chat_id, text):
    try:
        return requests.post(f"https://api.telegram.org/bot{token}/sendMessage",
                             data={"chat_id": chat_id, "text": text}, timeout=20).ok
    except requests.RequestException:   # the error text would contain the bot token, so return False instead
        return False


def main():
    city = find_city(os.environ.get("CITY") or "Kolkata")
    if not city:
        return "City not found. Check the CITY value."
    data = get_forecast(city["latitude"], city["longitude"])
    windows = rain_windows(data, local_now(data))
    testing = os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch"     # the "Run workflow" button
    if not windows and not testing:
        print("No rain likely in the next 12 hours, so no message.")
        return None
    text = message(city["name"], windows) if windows else f"Test OK: no rain likely in {city['name']} in the next 12 hours."
    print(text)
    if "--dry-run" in sys.argv:
        return None
    if not send_text(os.environ.get("BOT_TOKEN", ""), os.environ.get("CHAT_ID", ""), text):
        return "Telegram message failed. Check BOT_TOKEN and CHAT_ID in GitHub Secrets."
    return None


if __name__ == "__main__":
    sys.exit(main())
