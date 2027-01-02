import csv

import requests

for site in csv.DictReader(open("sites.csv", encoding="utf-8")):
    page = requests.get(site["url"], timeout=20)
    fine = page.ok and site["words"] in page.text
    print(site["name"], "fine" if fine else "PROBLEM")
