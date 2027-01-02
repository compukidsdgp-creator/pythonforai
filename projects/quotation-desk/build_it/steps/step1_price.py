from prices import PRICES


def price(product, pieces):
    for start, rupees in PRICES[product].items():
        if pieces >= start:
            each = rupees
    return each


print(price("kurta", 60))
