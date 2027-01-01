"""The look of the report. Written by Claude, the prompt is in prompts.txt.   make_excel(days, products, file)
days and products are two small tables of pandas: a name and the money beside it."""
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill

RUPEES = '[>=10000000]"₹"##\\,##\\,##\\,##0;[>=100000]"₹"##\\,##\\,##0;"₹"#,##0'      # ₹1,25,000
DARK, LIGHT, GOLD = PatternFill("solid", fgColor="1D2B53"), PatternFill("solid", fgColor="EEF2FB"), "FFC53D"


def make_excel(days, products, file="report.xlsx"):
    book = Workbook()
    s = book.active
    s.title = "Report"
    s.sheet_view.showGridLines = False
    last = days.index[-1]
    s["A1"], s["A2"] = f"Report: {last:%d %B %Y}", "Sales of the day"
    s["B2"] = float(products.sum())                                          # a finished number: a phone shows it, too
    s["A4"], s["B4"] = "Product", "Money"
    for i, (name, money) in enumerate(products.sort_values(ascending=False).items(), 5):
        s[f"A{i}"], s[f"B{i}"] = name, float(money)
    first = 5 + len(products) + 1
    s[f"A{first}"], s[f"B{first}"] = "Day", "Money"
    for i, (day, money) in enumerate(days.items(), first + 1):
        s[f"A{i}"], s[f"B{i}"] = f"{day:%d %b}", float(money)
    end = first + len(days)
    for r in range(1, end + 1):
        for c in s[f"A{r}:B{r}"][0]:
            head = r in (1, 2, 4, first)
            c.fill = DARK if head else LIGHT
            c.font = Font(size=22 if r == 2 and c.column == 2 else 17 if r == 1 else 14, bold=head, color=GOLD if r == 2 and c.column == 2 else "FFFFFF" if head else "1D2B53")
            c.alignment = Alignment(vertical="center", horizontal="right" if c.column == 2 else "left")
            if c.column == 2:
                c.number_format = RUPEES
        s.row_dimensions[r].height = 36 if r < 3 else 23
    for r in (3, first - 1):
        for c in s[f"A{r}:B{r}"][0]:
            c.fill = PatternFill()
    s.column_dimensions["A"].width, s.column_dimensions["B"].width, s.column_dimensions["C"].width = 30, 20, 3
    chart = BarChart()
    chart.title, chart.legend, chart.gapWidth = f"The last {len(days)} days", None, 50
    chart.add_data(Reference(s, min_col=2, min_row=first + 1, max_row=end))
    chart.set_categories(Reference(s, min_col=1, min_row=first + 1, max_row=end))
    chart.series[0].graphicalProperties.solidFill = "3D6BE5"
    chart.x_axis.delete = chart.y_axis.delete = False
    chart.y_axis.number_format = RUPEES
    chart.width, chart.height = 18, 11
    s.add_chart(chart, "D1")
    book.save(file)
    return file
