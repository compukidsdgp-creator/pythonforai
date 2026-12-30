# Why one bill in four does not add up, and the repair
import random

RATE = 5                                   # percent, half CGST and half SGST
PRICES = [490, 450, 420, 250, 220, 199.50, 180, 165, 320, 290]


def usual(rows):
    """Round and print the taxes, but calculate the total in a second way."""
    printed = 0
    for qty, price in rows:
        half = round(qty * price * RATE / 2 / 100, 2)
        printed += qty * price + half + half
    total = round(sum(q * p for q, p in rows) * (100 + RATE) / 100, 2)
    return round(printed, 2), total


def right(rows):
    """Whole paise, round every tax once, and the total is the sum of the printed numbers."""
    goods = sum(q * round(p * 100) for q, p in rows)
    half = (goods * RATE + 100) // 200     # half a paisa goes up
    return goods, half, half, goods + half + half


ravi = [(50, 199.50), (50, 199.50)]
print("Ravi, usual way:  printed numbers %.2f, total %.2f" % usual(ravi))
goods, cgst, sgst, total = right(ravi)
print(f"Ravi, right way:  {goods / 100:.2f} + {cgst / 100:.2f} + {sgst / 100:.2f} = {total / 100:.2f}")

rnd, wrong = random.Random(7), 0
for _ in range(10_000):
    rows = [(rnd.randint(1, 60), rnd.choice(PRICES)) for _ in range(rnd.randint(1, 4))]
    printed, total = usual(rows)
    wrong += printed != total
print(f"\nUsual way: {wrong} of 10000 bills do not add up")
print("The video used the shop's price steps, and there it was 2556.")
