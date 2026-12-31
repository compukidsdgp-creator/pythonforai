import photo
import sign
from urllib.parse import urlsplit, parse_qs

MY_ID = "asha.tea@example"

while True:
    text = photo.read(photo.choose())
    link = urlsplit(text)
    if link.scheme != "upi":
        sign.show("yellow", "Not a payment code", text)
        continue
    parts = parse_qs(link.query)
    to = parts["pa"][0]
    cost = "Rs " + parts["am"][0] if "am" in parts else "money"

    if link.netloc == "mandate":
        sign.show("red", "It can take money LATER", cost + " to " + to)
    elif to == MY_ID:
        sign.show("green", "This is my shop code", to)
    else:
        sign.show("red", "You will PAY " + cost, "to " + to)
