"""Makes shop.xlsx and the four files in the folder office again:   python make_files.py
The shop, its prices and its files are invented."""
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

HERE = Path(__file__).resolve().parent
PRICES = [("K102", "Peanuts", "500 g", 70, 85), ("K103", "Basmati rice", "5 kg", 410, 480), ("K111", "Turmeric", "200 g", 46, 60), ("K112", "Mustard oil", "1 litre", 142, 165),
          ("K106", "Washing powder", "1 kg", 92, 110), ("K109", "Sugar", "1 kg", 41, 48), ("K110", "Biscuits", "300 g", 34, 40), ("K108", "Salt", "1 kg", 21, 28),
          ("K101", "Wheat flour", "5 kg", 205, 240), ("K107", "Toor dal", "1 kg", 128, 150), ("K105", "Jaggery", "1 kg", 55, 70), ("K104", "Tea", "500 g", 215, 260)]
BILL = [("K104", 2), ("K101", 1), ("K107", 3), ("K112", 1), ("K109", 4)]
BOUGHT = [("5 Jan", "K107", 121), ("12 Jan", "K101", 198), ("19 Jan", "K107", 125), ("27 Jan", "K104", 215), ("2 Feb", "K107", 128), ("9 Feb", "K101", 205)]
HEAD = ["Code", "Item", "Pack", "Buying price", "Selling price"]


def sheet(book, name, head, rows, widths):
    s = book.create_sheet(name)
    for r in [head, *rows]:
        s.append(r)
    for c in s[1]:
        c.font, c.fill, c.alignment = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="13213A"), Alignment(horizontal="center")
    for letter, w in zip("ABCDEFGH", widths):
        s.column_dimensions[letter].width = w
    return s


def shop(path):
    b = Workbook()
    b.remove(b.active)
    s = sheet(b, "Bill", ["Code", "Qty", "VLOOKUP", "INDEX-MATCH", "XLOOKUP"], BILL, [9, 7, 15, 17, 15])
    s["A8"] = "BILL"
    for c in "CDE":
        s[f"{c}8"] = f"=SUMPRODUCT($B2:$B6,{c}2:{c}6)"
    for c in s[8]:
        c.font, c.fill = Font(bold=True, size=13), PatternFill("solid", fgColor="FFE699")
    sheet(b, "Prices", HEAD, PRICES, [9, 18, 10, 15, 15])
    sheet(b, "Bought", ["Date", "Code", "Price"], BOUGHT, [10, 9, 9])
    b.save(path)


def office(folder):
    """Four old files of an office, with 23 VLOOKUPs. Three of them have no FALSE."""
    folder.mkdir(exist_ok=True)
    plan = {"bill_march.xlsx": ("Bill", 6, {4}), "stock.xlsx": ("Stock", 8, set()), "order_list.xlsx": ("Orders", 5, {2, 6}), "price_tags.xlsx": ("Tags", 4, set())}
    for name, (title, n, bad) in plan.items():
        b = Workbook()
        b.remove(b.active)
        rows = [[PRICES[(i * 5) % 12][0], i % 4 + 1, f"=VLOOKUP(A{i},Prices!A:E,5{'' if i in bad else ',FALSE'})", f"=B{i}*C{i}"] for i in range(2, n + 2)]
        sheet(b, title, ["Code", "Qty", "Price", "Money"], rows, [9, 7, 12, 12])
        sheet(b, "Prices", HEAD, PRICES, [9, 18, 10, 15, 15])
        b.save(folder / name)


if __name__ == "__main__":
    shop(HERE / "shop.xlsx")
    office(HERE / "office")
    print("Made shop.xlsx and", len(list((HERE / "office").glob("*.xlsx"))), "office files")
