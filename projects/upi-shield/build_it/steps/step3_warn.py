import photo
import sign
from urllib.parse import urlsplit, parse_qs

text = photo.read("photos/refund.png")
link = urlsplit(text)
parts = parse_qs(link.query)
to = parts["pa"][0]
cost = "Rs " + parts["am"][0] if "am" in parts else "money"

sign.show("red", "You will PAY " + cost, "to " + to)
