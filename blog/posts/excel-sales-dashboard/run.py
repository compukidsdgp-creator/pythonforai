import csv
from io import StringIO

# Four sales from the file. A CSV file holds only text
data = StringIO("""East,Printer,24,9800
South,Laptop,12,52000
West,Printer,34,9800
North,Laptop,11,52000""")
rows = list(csv.reader(data))


def excel_sum(column):
    """SUM in Excel: numbers are added, text is left out without a word."""
    return sum(x for x in column if not isinstance(x, str))


print("First row:", rows[0])
print("Units sold:", excel_sum([row[2] for row in rows]), " <- why?")

# The repair: int makes a number out of the text
for row in rows:
    row[2:] = map(int, row[2:])

print("After int:", rows[0])
print("Units sold:", excel_sum([row[2] for row in rows]))

# The same job as SUMIFS
for region in ["North", "South", "East", "West"]:
    print(region, sum(u * p for r, _, u, p in rows if r == region))
