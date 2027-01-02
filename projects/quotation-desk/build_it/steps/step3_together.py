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
    return rows, sum(row[4] for row in rows)


print(quote([("kurta", "M", 20), ("kurta", "L", 40)]))
