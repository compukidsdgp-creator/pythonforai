from collections import defaultdict
from datetime import datetime, timedelta

# Date (day first), product, units, price. Change a row, then run it again.
sheet = """10/02/2027, Notebook, 35, 60
10/02/2027, School bag, 10, 850
11/02/2027, Notebook, 42, 60
11/02/2027, School bag, 12, 850
11/02/2027, Pen set, twenty, 120"""

today = datetime(2027, 2, 12)
by_day, products = defaultdict(int), defaultdict(int)

for number, line in enumerate(sheet.splitlines(), start=2):    # row 1 is the header
    date, product, units, price = [x.strip() for x in line.split(",")]
    try:
        day = datetime.strptime(date, "%d/%m/%Y")
        revenue = int(units) * int(price)
    except ValueError:
        print(f"Skipped row {number}: please check it.")
        continue
    by_day[day] += revenue
    if day == today - timedelta(days=1):
        products[product] += revenue

total, before = by_day[today - timedelta(days=1)], by_day[today - timedelta(days=2)]
print(f"Yesterday: ₹{total:,}")
if before:
    print(f"From the day before: {(total - before) / before:+.0%}")
if products:
    print("Top product:", max(products, key=products.get))
