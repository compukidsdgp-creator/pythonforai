import csv
from openpyxl import Workbook

wb = Workbook()
ws = wb.active
ws.title = "Sales"
rows = csv.reader(open("data/sales.csv"))
for n, row in enumerate(rows, start=1):
    ws.append(row)

wb.save("dashboard.xlsx")
