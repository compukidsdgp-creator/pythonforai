import csv
from pathlib import Path

import requests

from send import send

memory = Path("yesterday.txt")
before = memory.read_text().splitlines() if memory.exists() else []
bad = []

for site in csv.DictReader(open("sites.csv", encoding="utf-8")):
    try:
        page = requests.get(site["url"], timeout=20)
        fine = page.ok and site["words"] in page.text
    except requests.RequestException:
        fine = False
    print(site["name"], "fine" if fine else "PROBLEM")
    if not fine:
        bad.append(site["name"])

for name in bad:
    if name not in before:
        send(f"Problem: {name}")
for name in before:
    if name not in bad:
        send(f"Fine again: {name}")
memory.write_text("\n".join(bad))
