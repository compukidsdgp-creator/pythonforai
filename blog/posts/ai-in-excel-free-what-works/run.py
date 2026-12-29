# The idea without any AI: rules for the money, and a tiny sheet as a test.
import re

def amount(text):
    m = re.fullmatch(r"(?:₹|rs\.?)?(\d[\d,]*)(?:/-)?", text.lower().replace(" ", ""))
    return int(m[1].replace(",", "")) if m else None

for typed in ["₹1,250", "Rs. 1,250/-", "450/-", "about 300"]:
    clean = amount(typed)
    print(typed, "->", clean if clean is not None else "Check, a person must look")

# Six rows. You can see at once: 3 different people.
names = ["Kabir", "Asha", "Asha", "Kabir", "Ravi", "Kabir"]
ai_rule = len(names) - 1            # what the AI's formula did
right_rule = len(set(names))        # what we asked for
print("The AI's rule says", ai_rule, "people. In your head: 3")
print("The right rule says", right_rule)
