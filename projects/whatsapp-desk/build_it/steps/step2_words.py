ANSWERS = {
    "time": "We are open every day from 10 am to 8 pm, also on Sunday.",
    "price": "Cotton kurta: 490 each. 5 or more: 450 each.",
    "delivery": "We deliver inside the city in 2 days, for 40.",
    "exchange": "You can exchange within 7 days, with the bill.",
}


def reply(who, text):
    for word in ANSWERS:
        if word in text.lower():
            return ANSWERS[word]
    return "A person from the shop will answer you soon."
