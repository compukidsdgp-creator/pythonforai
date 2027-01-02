# What the phone says on four mornings. fine, sale, silent: change them
mornings = [
    {"Shop": "fine", "School": "fine", "Blog": "fine"},
    {"Shop": "sale", "School": "fine", "Blog": "fine"},
    {"Shop": "sale", "School": "silent", "Blog": "fine"},
    {"Shop": "fine", "School": "silent", "Blog": "fine"},
]

before = []
for day, sites in enumerate(mornings, 1):
    bad = [name for name, state in sites.items() if state != "fine"]
    news = [name for name in bad if name not in before]
    print("Morning", day, "-", "message: " + ", ".join(news) if news else "the phone is silent")
    before = bad
