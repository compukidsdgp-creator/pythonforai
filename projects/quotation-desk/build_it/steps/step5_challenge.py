import re

from prices import PRICES


def price(product, pieces):
    for start, rupees in PRICES[product].items():
        if pieces >= start:
            each = rupees
    return each


def quote(items):
    rows = []
    for product, size, pieces in items:
        together = sum(n for p, s, n in items if p == product)
        each = price(product, together)
        rows.append([product, size, pieces, each, pieces * each])
    if sum(row[4] for row in rows) < 1500:
        rows.append(["delivery", "", 1, 40, 40])
    return rows, sum(row[4] for row in rows)


def doubts(items, message):
    said = re.findall(r"\d+", message)
    read = re.findall(r"\d+", str(items))
    total = str(sum(pieces for product, size, pieces in items))
    wrong = [f"{n} is not in the message" for n in read if n not in said]
    wrong += [f"{n} is not in the table" for n in set(said) if said.count(n) > read.count(n) and n != total]
    return wrong
