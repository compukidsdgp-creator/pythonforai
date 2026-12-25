"""Send a text message to your phone through your own Telegram bot. No photo ever leaves the laptop."""
import requests


def send_text(token, chat_id, text):
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    try:
        return requests.post(url, data={"chat_id": chat_id, "text": text}, timeout=10).ok
    except requests.RequestException:   # the error text would contain the bot token, so return False instead
        return False
