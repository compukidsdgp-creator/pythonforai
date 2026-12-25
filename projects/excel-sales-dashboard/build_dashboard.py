"""Build the Excel sales dashboard from data/sales.csv — the same workbook the video builds by hand.

    python build_dashboard.py            → sales_dashboard.xlsx

Every number is a live Excel formula (no hard-coded results): add a row to the Sales table and the summary,
KPI cards and charts update when Excel recalculates."""
import csv
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.table import Table, TableStyleInfo

HERE = Path(__file__).resolve().parent
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
REGIONS = ["North", "South", "East", "West"]
INR = '[>=10000000]"₹"##\\,##\\,##\\,##0;[>=100000]"₹"##\\,##\\,##0;"₹"#,##0'   # Indian digit grouping
F = "Arial"
GREEN, DARK, GOLD = "1E7B4F", "123C2A", "F2B544"


def build(csv_path=HERE / "data" / "sales.csv", out=HERE / "sales_dashboard.xlsx"):
    rows = list(csv.DictReader(open(csv_path, newline="", encoding="utf-8")))
    wb = Workbook()

    # ---- Data: the raw table + Revenue and Month formula columns
    ws = wb.active
    ws.title = "Data"
    ws.append(["Date", "Region", "Product", "Units", "Price", "Revenue", "Month"])
    for i, r in enumerate(rows, start=2):
        ws.append([date.fromisoformat(r["Date"]), r["Region"], r["Product"], int(r["Units"]), int(r["Price"]),
                   f"=D{i}*E{i}", f'=TEXT(A{i},"mmm")'])
        ws.cell(i, 1).number_format = "dd-mmm-yy"
        ws.cell(i, 5).number_format = INR
        ws.cell(i, 6).number_format = INR
    last = len(rows) + 1
    t = Table(displayName="Sales", ref=f"A1:G{last}")
    t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium7", showRowStripes=True)
    ws.add_table(t)
    for col, w in zip("ABCDEFG", (12, 10, 11, 8, 11, 14, 8)):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A2"

    # ---- Summary: SUMIFS by region and by month
    sm = wb.create_sheet("Summary")
    sm["A1"], sm["B1"] = "Region", "Revenue"
    for i, reg in enumerate(REGIONS, start=2):
        sm[f"A{i}"] = reg
        sm[f"B{i}"] = f"=SUMIFS(Sales[Revenue],Sales[Region],A{i})"
        sm[f"B{i}"].number_format = INR
    sm["D1"], sm["E1"] = "Month", "Revenue"
    for i, m in enumerate(MONTHS, start=2):
        sm[f"D{i}"] = m
        sm[f"E{i}"] = f"=SUMIFS(Sales[Revenue],Sales[Month],D{i})"
        sm[f"E{i}"].number_format = INR
    for c in ("A1", "B1", "D1", "E1"):
        sm[c].font = Font(name=F, bold=True, color="FFFFFF")
        sm[c].fill = PatternFill("solid", fgColor=GREEN)
    for col, w in zip("ABCDE", (10, 14, 3, 8, 14)):
        sm.column_dimensions[col].width = w

    # ---- Dashboard: KPI cards + charts
    db = wb.create_sheet("Dashboard")
    db.sheet_view.showGridLines = False
    db["B2"] = "Sales Dashboard"
    db["B2"].font = Font(name=F, size=20, bold=True, color=DARK)
    cards = [("B", "Total revenue", "=SUM(Sales[Revenue])", INR),
             ("E", "Total units", "=SUM(Sales[Units])", "#,##0"),
             ("H", "Top region", "=_xlfn.XLOOKUP(MAX(Summary!B2:B5),Summary!B2:B5,Summary!A2:A5)", "@")]
    for col, label, formula, fmt in cards:
        db[f"{col}4"] = label
        db[f"{col}4"].font = Font(name=F, size=11, color="CFE5D8")
        db[f"{col}5"] = formula
        db[f"{col}5"].number_format = fmt
        db[f"{col}5"].font = Font(name=F, size=18, bold=True, color="FFFFFF")
        fill = PatternFill("solid", fgColor=GOLD if col == "H" else DARK)
        for r in (4, 5):
            for c in range(ord(col), ord(col) + 2):
                db[f"{chr(c)}{r}"].fill = fill
        db[f"{col}5"].alignment = Alignment(horizontal="left")
    db["B7"] = "Top region uses XLOOKUP (Excel 2021 / Microsoft 365 / Excel for the web)."
    db["B7"].font = Font(name=F, size=9, italic=True, color="6A756F")

    bar = BarChart()
    bar.title = "Revenue by region"
    bar.add_data(Reference(sm, min_col=2, min_row=1, max_row=5), titles_from_data=True)
    bar.set_categories(Reference(sm, min_col=1, min_row=2, max_row=5))
    line = LineChart()
    line.title = "Revenue by month"
    line.add_data(Reference(sm, min_col=5, min_row=1, max_row=13), titles_from_data=True)
    line.set_categories(Reference(sm, min_col=4, min_row=2, max_row=13))
    for ch, anchor in ((bar, "B9"), (line, "H9")):
        ch.roundedCorners = False
        ch.legend = None
        ch.x_axis.delete = False
        ch.y_axis.delete = False
        ch.title.overlay = False
        ch.width, ch.height = 15, 8
        db.add_chart(ch, anchor)
    for c in "BCDEFGHIJ":
        db.column_dimensions[c].width = 13

    for sheet in (ws, sm):
        for row in sheet.iter_rows():
            for cell in row:
                if cell.font.name != F:
                    cell.font = Font(name=F, bold=cell.font.bold, color=cell.font.color)
    wb.save(out)
    return out


if __name__ == "__main__":
    print("wrote", build())
