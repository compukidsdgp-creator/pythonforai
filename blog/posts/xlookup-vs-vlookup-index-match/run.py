# Three ways to find a price. No Excel here, only Python.
head = ["Code", "Item", "Buying", "Selling"]
rows = [["K101", "Wheat flour", 205, 240], ["K107", "Toor dal", 128, 150], ["K104", "Tea", 215, 260]]

def vlookup(code, number):              # counts columns
    for row in rows:
        if row[0] == code:
            return row[number - 1]

def index_match(code, name):            # one finds the row, one takes the price
    codes = [row[0] for row in rows]
    prices = [row[head.index(name)] for row in rows]
    return prices[codes.index(code)]

def xlookup(code, name, missing="Not found"):
    where = head.index(name)
    return next((row[where] for row in rows if row[0] == code), missing)

def show(title):
    print(title, "| VLOOKUP", vlookup("K104", 4), "| INDEX-MATCH", index_match("K104", "Selling"), "| XLOOKUP", xlookup("K104", "Selling"))

show("Before")
head.insert(2, "Shelf")                 # one new column
for row, shelf in zip(rows, ["B1", "B2", "C1"]):
    row.insert(2, shelf)
show("After ")
print("A code that is not there:", xlookup("K199", "Selling"))
