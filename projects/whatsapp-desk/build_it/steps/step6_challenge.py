import ai
from send import send

ANSWERS = {
    "opening hours": "We are open every day from 10 am to 8 pm, also on Sunday.",
    "price of a kurta": "Cotton kurta: 490 each. 5 or more: 450 each.",
    "delivery": "We deliver inside the city in 2 days, for 40.",
    "exchange": "You can exchange within 7 days, with the bill.",
}
TROUBLE = ["fata", "phata", "torn", "refund", "paise wapas", "nahi aaya", "complaint"]
QUIET = set()


def reply(who, text):
    if text.strip().lower() == "stop":
        QUIET.add(who)
        return "OK. You get no more messages from us."
    if text.strip().lower() == "start":
        QUIET.discard(who)
        return "Welcome back!"
    if who in QUIET:
        return None
    if any(word in text.lower() for word in TROUBLE):
        send(f"Call {who} now: {text}")
        return "I am sorry. A person from the shop will call you now."
    title = ai.pick(text, ANSWERS)
    if title:
        return ANSWERS[title]
    return "A person from the shop will answer you soon."
