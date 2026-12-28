"""Reads a QR code and says in plain words what it will do. Nothing is paid and nothing is sent anywhere."""
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import cv2
import numpy as np


def read_qr(photo):
    """The text inside a QR code, or "" if none is found. photo = a file name, or the bytes of a picture."""
    data = photo if isinstance(photo, bytes) else Path(photo).read_bytes()
    image = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR) if data else None
    if image is None:
        return ""
    reader = cv2.QRCodeDetectorAruco()
    for size in (1.0, 2.0, 0.5):                       # small and large photos need another size
        text, _, _ = reader.detectAndDecode(cv2.resize(image, None, fx=size, fy=size))
        if text:
            return text
    return ""


def parse(text):
    """Split upi://pay?pa=...&am=... into its parts."""
    link = urlsplit(text.strip())
    if link.scheme.lower() != "upi":
        return None
    part = {k.lower(): v[0] for k, v in parse_qs(link.query).items()}
    return {"action": (link.netloc or link.path).lower().strip("/"),
            "to": part.get("pa", ""), "name": part.get("pn", ""), "amount": part.get("am", ""), "note": part.get("tn", "")}


def explain(text, my_id=""):
    """What the code does: (colour, headline, list of facts)."""
    if not text:
        return "grey", "No QR code found", ["Take a straight, sharp photo and try again."]
    upi = parse(text)
    if upi is None:
        if ".apk" in text.lower():
            return "red", "It installs an app file. Do not open it", [text]
        if text.lower().startswith(("http://", "https://")):
            return "yellow", "It opens a website, not a payment", [text, "Never type your UPI PIN on a website."]
        return "yellow", "This is not a UPI payment code", [text]
    facts = [f"UPI ID: {upi['to']}"]
    if upi["name"]:
        facts.append(f"Name written in the code: {upi['name']} (anyone can write any name here)")
    if upi["note"]:
        facts.append(f"Message: {upi['note']}")
    if my_id:                                          # a shopkeeper checks the code on the counter
        mine = upi["to"].lower() == my_id.strip().lower()
        return ("green", "This is your own code", facts) if mine else ("red", "This is NOT your code. Do not use it", facts + [f"Your UPI ID: {my_id}"])
    if upi["action"] == "mandate":
        return "red", "It asks for permission to take money later", facts
    amount = f"Rs {float(upi['amount']):,.2f}" if upi["amount"].replace(".", "", 1).isdigit() else "money"
    return "red" if upi["amount"] else "yellow", f"You will PAY {amount}. You will not receive anything", facts


if __name__ == "__main__":
    import sys
    colour, headline, facts = explain(read_qr(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else "")
    print(f"[{colour.upper()}] {headline}")
    for fact in facts:
        print("  -", fact)
