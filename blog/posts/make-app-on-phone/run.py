import json

diary = {}                                   # like localStorage: it keeps only text


def load():
    return json.loads(diary.get("kharcha", "[]"))


def add(amount):
    items = load()
    items.append(amount)
    diary["kharcha"] = json.dumps(items)     # the list becomes text


for amount in (40, 25, 150):
    add(amount)

print("In the diary:", diary["kharcha"])
print("App opened again, total:", sum(load()))
