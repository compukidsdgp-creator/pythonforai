# Who is next, and is the condition still there?
import re

HOURS = {"damaged": 4, "money back": 8, "question": 12}
URGENT = ["wedding", "tomorrow", "urgent"]

mails = [
    ("Neel", "question", "Do you have size M?"),
    ("Kabir", "money back", "I paid two times."),
    ("Ravi", "damaged", "A button is missing."),
    ("Asha", "damaged", "The sleeve is torn, and the wedding is tomorrow!"),
]


def hours_left(kind, text):
    words = re.findall(r"\w+", text.lower())
    return 1 if any(w in words for w in URGENT) else HOURS[kind]


print("Who is next?")
for name, kind, text in sorted(mails, key=lambda m: hours_left(m[1], m[2])):
    print(f"  {hours_left(kind, text):>2} h  {name}: {text}")

rule = "If we do not have the right item, we return the money within 5 working days."
draft = "We will return your money within 5 working days."


def check(draft, rule):
    warnings = [f"{n} is not in the rule" for n in re.findall(r"\d+", draft) if n not in re.findall(r"\d+", rule)]
    if re.search(r"\bif\b", rule, re.I) and not re.search(r"\bif\b", draft, re.I):
        warnings.append("the rule has a condition, the draft has none")
    return warnings


print("\nDraft:", draft)
print("Check:", check(draft, rule) or "no warning, now a person reads it")
