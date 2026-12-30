# Add the sizes first, then count the numbers of the AI
import re

PRICES = {"kurta": [(1, 490), (5, 450), (50, 420)]}      # from this many pieces: this price

message = "We need 60 kurtas: 20 in M, 25 in L and 15 in XL."
table = [("kurta", "M", 20), ("kurta", "L", 25), ("kurta", "XL", 15)]      # what the AI wrote


def price(product, pieces):
    return [p for start, p in PRICES[product] if pieces >= start][-1]


wrong = sum(qty * price(name, qty) for name, size, qty in table)
pieces = sum(qty for name, size, qty in table)
right = sum(qty * price(name, pieces) for name, size, qty in table)
print("Each size alone: ", wrong)
print("All sizes added: ", right)
print("Too much:        ", wrong - right)


def check(table, message):
    said = [int(n) for n in re.findall(r"\d+", message)]
    have = [qty for name, size, qty in table]
    warnings = [f"{n} is not in the message" for n in have if n not in said]
    for n in dict.fromkeys(said):
        if n != sum(have) and have.count(n) < said.count(n):
            warnings.append(f"{n} is missing in the table")
    return warnings


print("\nCheck:", check(table, message) or "no warning, now a person reads it")

bad = [("shirt", "30", 40), ("shirt", "32", 10)]                          # a real mistake of our AI
print("Check:", check(bad, "40 shirts and 35 bigger ones"))
