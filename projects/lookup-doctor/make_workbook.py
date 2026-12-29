"""Makes lookup-practice.xlsx: a small shop, one bill, and the same lookup done in three ways."""
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

# Sample data, invented for practice. The codes are not in order, on purpose.
PRICES = [
    ("K102", "Peanuts", "500 g", 70, 85),
    ("K103", "Basmati rice", "5 kg", 410, 480),
    ("K111", "Turmeric", "200 g", 46, 60),
    ("K112", "Mustard oil", "1 litre", 142, 165),
    ("K106", "Washing powder", "1 kg", 92, 110),
    ("K109", "Sugar", "1 kg", 41, 48),
    ("K110", "Biscuits", "300 g", 34, 40),
    ("K108", "Salt", "1 kg", 21, 28),
    ("K101", "Wheat flour", "5 kg", 205, 240),
    ("K107", "Toor dal", "1 kg", 128, 150),
    ("K105", "Jaggery", "1 kg", 55, 70),
    ("K104", "Tea", "500 g", 215, 260),
]
BILL = [("K104", 2), ("K101", 1), ("K107", 3), ("K112", 1), ("K109", 4)]
# The same item bought again and again: the last line is today's price.
PURCHASES = [("2027-01-05", "K107", 121), ("2027-01-12", "K101", 198), ("2027-01-19", "K107", 125),
             ("2027-01-27", "K104", 215), ("2027-02-02", "K107", 128), ("2027-02-09", "K101", 205)]
SLABS = [(0, 0), (500, 0.02), (1000, 0.05), (2500, 0.08)]

HEAD, INK = PatternFill("solid", fgColor="13213A"), Font(bold=True, color="FFFFFF")
X = "_xlfn.XLOOKUP"  # how a new function is written inside an .xlsx file; Excel shows it as XLOOKUP


def sheet(book, name, head, rows, widths):
    s = book.create_sheet(name)
    s.append(head)
    for r in rows:
        s.append(r)
    for c in s[1]:
        c.fill, c.font, c.alignment = HEAD, INK, Alignment(horizontal="center")
    for i, w in enumerate(widths, 1):
        s.column_dimensions[get_column_letter(i)].width = w
    s.freeze_panes = "A2"
    return s


def build(path="lookup-practice.xlsx"):
    book = Workbook()
    book.remove(book.active)
    n = len(PRICES) + 1
    rng, codes, sell = f"Prices!$A$2:$E${n}", f"Prices!$A$2:$A${n}", f"Prices!$E$2:$E${n}"

    sheet(book, "Prices", ["Code", "Item", "Pack", "Buying price", "Selling price"], PRICES, [10, 20, 12, 14, 14])

    rows = []
    for i, (code, qty) in enumerate(BILL, 2):
        rows.append([code, qty,
                     f"=VLOOKUP(A{i},{rng},5,FALSE)",
                     f"=INDEX({sell},MATCH(A{i},{codes},0))",
                     f'={X}(A{i},{codes},{sell},"Not found")',
                     f"=B{i}*C{i}", f"=B{i}*D{i}", f"=B{i}*E{i}"])
    end = len(BILL) + 1
    rows.append(["Total", None, None, None, None] + [f"=SUM({c}2:{c}{end})" for c in "FGH"])
    sheet(book, "Bill", ["Code", "Qty", "VLOOKUP", "INDEX-MATCH", "XLOOKUP", "Bill: VLOOKUP", "Bill: INDEX-MATCH", "Bill: XLOOKUP"],
          rows, [10, 8, 13, 15, 13, 17, 20, 17])

    rows = [[p[0], f"=VLOOKUP(A{i},{rng},5)", f"=VLOOKUP(A{i},{rng},5,FALSE)"] for i, p in enumerate(PRICES, 2)]
    sheet(book, "Without FALSE", ["Code", "4th part missing", "With FALSE"], rows, [10, 18, 14])

    k = len(PURCHASES) + 1
    sheet(book, "Purchases", ["Date", "Code", "Buying price"], PURCHASES, [14, 10, 14])
    items = f"Prices!$B$2:$B${n}"
    sheet(book, "More", ["What", "Answer"], [
        ["Code of Tea (look to the left): XLOOKUP", f'={X}("Tea",{items},{codes},"Not found")'],
        ["Code of Tea (look to the left): INDEX-MATCH", f'=INDEX({codes},MATCH("Tea",{items},0))'],
        ["First price of K107", f'={X}("K107",Purchases!$B$2:$B${k},Purchases!$C$2:$C${k},"Not found")'],
        ["Last price of K107 (search from the end)", f'={X}("K107",Purchases!$B$2:$B${k},Purchases!$C$2:$C${k},"Not found",0,-1)'],
        ["A code that is not there: XLOOKUP", f'={X}("K199",{codes},{sell},"Not found")'],
        ["A code that is not there: VLOOKUP", f'=VLOOKUP("K199",{rng},5,FALSE)'],
        ["A space after the code: VLOOKUP", f'=VLOOKUP("K104 ",{rng},5,FALSE)'],
        ["A space after the code: INDEX-MATCH", f'=INDEX({sell},MATCH("K104 ",{codes},0))'],
        ["A space after the code: XLOOKUP", f'={X}("K104 ",{codes},{sell},"Not found")'],
        ["The space removed with TRIM", f'={X}(TRIM("K104 "),{codes},{sell},"Not found")'],
        ["Discount for our bill (slabs in order, 4th part TRUE)", "=VLOOKUP(Bill!G7,Slabs!$A$2:$B$5,2,TRUE)"],
    ], [52, 16])
    sheet(book, "Slabs", ["Bill from", "Discount"], SLABS, [12, 12])
    book.save(path)
    return path


if __name__ == "__main__":
    print("Made", build())
