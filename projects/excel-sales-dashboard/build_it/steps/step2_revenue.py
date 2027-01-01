import csv
from openpyxl import Workbook

wb = Workbook()
ws = wb.active
ws.title = "Sales"
rows = csv.reader(open("data/sales.csv"))
for n, row in enumerate(rows, start=1):
    ws.append(row + [f"=D{n}*E{n}"])
ws["F1"] = "Revenue"

wb.save("dashboard.xlsx")
