import csv
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from look import dress

wb = Workbook()
ws = wb.active
ws.title = "Sales"
rows = csv.reader(open("data/sales.csv"))
for n, row in enumerate(rows, start=1):
    if n > 1:
        row[3:] = map(int, row[3:])
    ws.append(row + [f"=D{n}*E{n}"])
ws["F1"] = "Revenue"

board = wb.create_sheet("Dashboard", 0)
board["A1"] = "Total sales"
board["B1"] = "=SUM(Sales!F:F)"
board["A2"] = "Units sold"
board["B2"] = "=SUM(Sales!D:D)"
regions = ["North", "South", "East", "West"]
for n, region in enumerate(regions, start=5):
    board[f"A{n}"] = region
    board[f"B{n}"] = f"=SUMIFS(Sales!F:F, Sales!B:B, A{n})"
products = ["Laptop", "Printer", "Tablet"]
for n, product in enumerate(products, start=11):
    board[f"A{n}"] = product
    board[f"B{n}"] = f"=SUMIFS(Sales!F:F, Sales!C:C, A{n})"

names = Reference(range_string="Dashboard!A5:A8")
numbers = Reference(range_string="Dashboard!B5:B8")
chart = BarChart()
chart.add_data(numbers)
chart.set_categories(names)
board.add_chart(chart, "D1")
dress(wb)
wb.save("dashboard.xlsx")
