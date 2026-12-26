sales = [            # region, product, units, price
    ("East", "Printer", 24, 9800),
    ("South", "Laptop", 12, 52000),
    ("West", "Printer", 34, 9800),
    ("South", "Printer", 33, 9800),
    ("North", "Printer", 34, 9800),
    ("West", "Tablet", 29, 18500),
    ("North", "Laptop", 11, 52000),
    ("East", "Laptop", 8, 52000),
]

# The same job as SUMIFS: add the revenue of each region
total = {}
for region, product, units, price in sales:
    total[region] = total.get(region, 0) + units * price

for region, revenue in total.items():
    print(f"{region:6} Rs {revenue:>9,}")

# The same job as XLOOKUP with MAX: who is on top?
print("Top region:", max(total, key=total.get))
