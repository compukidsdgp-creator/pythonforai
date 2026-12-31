import photo
from urllib.parse import urlsplit, parse_qs

text = photo.read("photos/refund.png")
link = urlsplit(text)
parts = parse_qs(link.query)
to = parts["pa"][0]
cost = parts["am"][0]
print("Money goes to:", to)
print("Amount:", cost)
