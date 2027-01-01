import csv
from openpyxl import Workbook

wb = Workbook()
ws = wb.active
ws.title = "Sales"
rows = csv.reader(open("data/sales.csv"))
for n, row in enumerate(rows, start=1):
    ws.append(row + [f"=D{n}*E{n}"])
ws["F1"] = "Revenue"

board = wb.create_sheet("Dashboard", 0)
regions = ["North", "South", "East", "West"]
for n, region in enumerate(regions, start=5):
    board[f"A{n}"] = region
    board[f"B{n}"] = f"=SUMIFS(Sales!F:F, Sales!B:B, A{n})"

wb.save("dashboard.xlsx")
