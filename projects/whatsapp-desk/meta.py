"""The official way out: Meta's WhatsApp Cloud API. The four secrets come from the environment, never from the code."""
import os

import requests

VERSION = "v25.0"
NEEDED = ("WA_TOKEN", "WA_PHONE_ID", "WA_APP_SECRET", "WA_VERIFY")


def missing():
    return [n for n in NEEDED if not os.environ.get(n)]


def send(to, words):
    """to = {'to': number} or {'recipient': user id}. Returns Meta's id of the message."""
    r = requests.post(f"https://graph.facebook.com/{VERSION}/{os.environ['WA_PHONE_ID']}/messages", timeout=20,
                      headers={"Authorization": f"Bearer {os.environ['WA_TOKEN']}"},
                      json={"messaging_product": "whatsapp", "recipient_type": "individual", **to, "type": "text", "text": {"body": words[:4096]}})
    r.raise_for_status()
    return r.json()["messages"][0]["id"]
