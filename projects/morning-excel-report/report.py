"""Makes sales_report.xlsx: yesterday's cards, a 7-day chart, the products and all the data."""
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill

INR = '[>=10000000]"₹"##\\,##\\,##\\,##0;[>=100000]"₹"##\\,##\\,##0;"₹"#,##0'      # Excel shows ₹1,25,000
DARK, GOLD, WHITE = "123C2A", "F2B544", "FFFFFF"


def rupees(n):
    """125000 → ₹1,25,000"""
    sign, s = "-" if round(n) < 0 else "", str(abs(int(round(n))))
    head, tail = s[:-3], s[-3:]
    while len(head) > 2:
        head, tail = head[:-2], head[-2:] + "," + tail
    return sign + "₹" + (head + "," if head else "") + tail


def percent(change):
    return "no sales the day before" if change is None else f"{change:+.0%} from the day before"


def make_excel(n, df, path="sales_report.xlsx"):
    wb = Workbook()
    ws = wb.active
    ws.title = "Report"
    ws.sheet_view.showGridLines = False
    ws["B2"] = f"Sales report: {n['day']:%d %b %Y}"
    ws["B2"].font = Font(size=20, bold=True, color=DARK)
    top = n["products"].index[0] if len(n["products"]) else "-"
    cards = [("B", "Yesterday", float(n["total"]), INR), ("C", "Units sold", float(n["units"]), "#,##0"),
             ("E", "This month", float(n["month"]), INR), ("F", "Top product", top, "@")]
    for col, name, value, style in cards:
        ws[f"{col}4"], ws[f"{col}5"] = name, value               # the finished number, not a formula
        ws[f"{col}5"].number_format = style
        for row in (4, 5):
            ws[f"{col}{row}"].font = Font(size=11 if row == 4 else 16, bold=row == 5, color=WHITE)
            ws[f"{col}{row}"].fill = PatternFill("solid", fgColor=DARK)
    ws["B5"].alignment = ws["C5"].alignment = ws["E5"].alignment = Alignment(horizontal="left")
    ws["B6"] = percent(n["change"])

    ws["B8"], ws["C8"] = "Day", "Revenue"
    for i, (day, total) in enumerate(n["week"], start=9):
        ws[f"B{i}"], ws[f"C{i}"] = f"{day:%a %d}", float(total)
        ws[f"C{i}"].number_format = INR
    ws["E8"], ws["F8"] = "Product", "Yesterday"
    for i, (product, total) in enumerate(n["products"].items(), start=9):
        ws[f"E{i}"], ws[f"F{i}"] = product, float(total)
        ws[f"F{i}"].number_format = INR
    for cell in ("B8", "C8", "E8", "F8"):
        ws[cell].font = Font(bold=True)
        ws[cell].fill = PatternFill("solid", fgColor=GOLD)
    for col, width in zip("ABCDEFG", (3, 18, 16, 4, 18, 18, 3)):
        ws.column_dimensions[col].width = width

    chart = BarChart()
    chart.title, chart.legend = "Last 7 days", None
    chart.add_data(Reference(ws, min_col=3, min_row=8, max_row=15), titles_from_data=True)
    chart.set_categories(Reference(ws, min_col=2, min_row=9, max_row=15))
    chart.x_axis.delete = chart.y_axis.delete = False
    chart.width, chart.height = 17, 8
    ws.add_chart(chart, "H4")

    data = wb.create_sheet("Data")
    data.append(list(df.columns))
    for row in df.itertuples(index=False):
        data.append([row.Date.to_pydatetime(), row.Product, float(row.Units), float(row.Price), float(row.Revenue)])
        data.cell(data.max_row, 1).number_format = "dd-mmm-yy"
    data.freeze_panes = "A2"
    data.column_dimensions["A"].width = data.column_dimensions["B"].width = 14
    wb.save(path)
    return path


def message(n, bad_rows=()):
    lines = [f"📊 Sales report: {n['day']:%d %b %Y}"]
    if n["total"]:
        lines += [f"Total: {rupees(n['total'])} ({percent(n['change'])})", f"Top product: {n['products'].index[0][:60]}"]
    else:
        lines += ["No sales in the sheet for this day. Was it filled in?"]
    lines += [f"This month: {rupees(n['month'])}"]
    if bad_rows:
        lines += [f"⚠️ Skipped {len(bad_rows)} row(s). Please check row {', '.join(map(str, bad_rows[:5]))}."]
    return "\n".join(lines)
