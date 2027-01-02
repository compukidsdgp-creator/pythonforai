import csv

import requests

for site in csv.DictReader(open("sites.csv", encoding="utf-8")):
    page = requests.get(site["url"], timeout=20)
    print(site["name"], page.status_code)
