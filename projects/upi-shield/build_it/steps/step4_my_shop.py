import photo
import sign
from urllib.parse import urlsplit, parse_qs

text = photo.read("photos/shop_1.png")
link = urlsplit(text)
parts = parse_qs(link.query)
to = parts["pa"][0]
cost = "Rs " + parts["am"][0] if "am" in parts else "money"

if parts["pn"][0] == "Asha Tea Stall":
    sign.show("green", "This is my shop code", to)
else:
    sign.show("red", "You will PAY " + cost, "to " + to)
