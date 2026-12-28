# Pretend internet: the page that each address gives back. Break something, then run it again.
pages = {
    "home": (200, "Python for AI: learn step by step"),
    "blog": (200, "Tips for Learners"),
    "shop": (200, "Just a moment..."),      # 200, but not the page we want!
    "old":  (404, ""),
}
must_have = {"home": "Python for AI", "blog": "Tips", "shop": "Our prices", "old": "Welcome"}
last_time = {"home": True, "blog": True, "shop": True, "old": False}      # yesterday

news = []
for name, (status, text) in pages.items():
    fine = status == 200 and must_have[name] in text
    print("OK " if fine else "BAD", name, status)
    if fine != last_time[name]:
        news.append(name + (" is back" if fine else " has a problem"))

print("Message:", ", ".join(news) if news else "none, because nothing changed")
