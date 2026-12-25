"""Send a photo to your Telegram chat through your own bot."""
import requests


def send_photo(token, chat_id, jpg_bytes, caption):
    url = f"https://api.telegram.org/bot{token}/sendPhoto"
    try:
        r = requests.post(
            url,
            data={"chat_id": chat_id, "caption": caption},
            files={"photo": ("alert.jpg", jpg_bytes, "image/jpeg")},
            timeout=20,
        )
        return r.ok
    except requests.RequestException:   # the error text would contain the bot token, so return False instead
        return False
