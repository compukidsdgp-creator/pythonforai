"""The official door, ready to use:  python whatsapp.py
Meta's WhatsApp Cloud API sends every message to this program, it asks YOUR reply(who, text), and sends the answer back. READ_ME_FIRST.txt says how to connect it.
The four secrets come from the environment, never from the code: WA_TOKEN, WA_PHONE_ID, WA_APP_SECRET, WA_VERIFY."""
import hashlib
import hmac
import json
import os
import queue
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

import requests

from send import send as ring                                  # the phone of the shop

VERSION, NEEDED = "v25.0", ("WA_TOKEN", "WA_PHONE_ID", "WA_APP_SECRET", "WA_VERIFY")
jobs, seen, lock = queue.Queue(), set(), threading.Lock()


def genuine(body, seal):
    """Meta signs every message with the app secret. No right seal, no entry."""
    mine = "sha256=" + hmac.new(os.environ["WA_APP_SECRET"].encode(), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(mine.encode(), (seal or "").encode())


def read(data):
    """The messages in one delivery: (id, number, name, text, time). A photo or a voice note has no text: None"""
    for entry in data.get("entry", []):
        for change in entry.get("changes", []):
            v = change.get("value", {})
            names = {c.get("wa_id"): c.get("profile", {}).get("name") for c in v.get("contacts", [])}
            for m in v.get("messages", []):
                if m.get("from") and m.get("type") != "reaction":
                    yield m["id"], m["from"], names.get(m["from"]) or "Customer", m["text"]["body"] if m.get("type") == "text" else None, int(m["timestamp"])


def send(number, words):
    r = requests.post(f"https://graph.facebook.com/{VERSION}/{os.environ['WA_PHONE_ID']}/messages", timeout=20, headers={"Authorization": f"Bearer {os.environ['WA_TOKEN']}"},
                      json={"messaging_product": "whatsapp", "recipient_type": "individual", "to": number, "type": "text", "text": {"body": words[:4096]}})
    r.raise_for_status()


def answer(number, name, text, when, out=send):
    """One message. Free text only within 24 hours after the customer wrote: an old one waits for a person."""
    import my_bot
    if time.time() - when > 23 * 3600:
        return print("An old message, please answer it yourself:", name)
    if text is None:
        return ring(f"Call {name} {number}: a photo, a voice note or a file, which the bot cannot read")
    words = my_bot.reply(f"{name} {number}", text)
    if words:
        out(number, words)
    print("answered" if words else "silent", flush=True)


def worker():
    while True:
        job = jobs.get()
        try:
            answer(*job)
        except Exception as e:                                 # one bad message must not stop the bot, and no secret may be printed
            print("This one needs a person:", job[1], type(e).__name__, flush=True)


class Door(BaseHTTPRequestHandler):
    def done(self, code, text=b""):
        self.send_response(code)
        self.send_header("Content-Length", str(len(text)))
        self.end_headers()
        self.wfile.write(text)

    def do_GET(self):
        """Meta asks once: do you know the word WA_VERIFY?"""
        q = {k: v[0] for k, v in parse_qs(urlparse(self.path).query).items()}
        ok = q.get("hub.mode") == "subscribe" and hmac.compare_digest(q.get("hub.verify_token", "").encode(), os.environ["WA_VERIFY"].encode())
        self.done(200, q.get("hub.challenge", "").encode()) if ok else self.done(403)

    def do_POST(self):
        size = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(size) if 0 < size <= 4_000_000 else b""
        if not genuine(body, self.headers.get("X-Hub-Signature-256")):
            return self.done(403)
        self.done(200)                                         # first say "I have it", then think. Otherwise Meta sends it again
        try:
            for mid, number, name, text, when in read(json.loads(body)):
                with lock:                                     # Meta sometimes sends the same message twice: it is answered once
                    new = mid not in seen
                    seen.add(mid)
                if new:
                    jobs.put((number, name, text, when))
        except (ValueError, KeyError, AttributeError, TypeError) as e:
            print("a message that we cannot read:", type(e).__name__)

    def log_message(self, *a):                                 # the address holds WA_VERIFY: it does not go into the window
        pass


if __name__ == "__main__":
    missing = [n for n in NEEDED if not os.environ.get(n)]
    if missing:
        sys.exit("Please set first: " + ", ".join(missing) + ". No Meta account yet? Then use: python practice_chat.py")
    threading.Thread(target=worker, daemon=True).start()
    print("The door is open on port 8000. Stop it with Ctrl + C.")
    ThreadingHTTPServer(("127.0.0.1", 8000), Door).serve_forever()
