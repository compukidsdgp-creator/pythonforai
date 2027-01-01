"""The look of the dashboard: colours, large numbers, the ₹ sign. Written by Claude, the prompt is in prompts.txt.
It changes no number and no formula."""
from openpyxl.chart.label import DataLabelList
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.properties import PageSetupProperties

GREEN, PALE, GOLD, INK = "0F5C3F", "E8F3EC", "F2B544", "17231F"
RUPEES = '[>=10000000]"₹"##\\,##\\,##\\,##0;[>=100000]"₹"##\\,##\\,##0;"₹"#,##0'


def dress(wb):
    sales, board = wb["Sales"], wb["Dashboard"]
    for cell in sales[1]:
        cell.font, cell.fill = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor=GREEN)
    for row in sales.iter_rows(min_row=2):
        row[4].number_format = row[5].number_format = RUPEES
    for letter, wide in zip("ABCDEF", (12, 10, 11, 8, 11, 15)):
        sales.column_dimensions[letter].width = wide
    sales.freeze_panes = "A2"

    board.sheet_view.showGridLines = False
    for letter, wide in zip("ABC", (18, 29, 2)):
        board.column_dimensions[letter].width = wide
    board.page_setup.orientation, board.page_setup.fitToHeight = "landscape", 0
    board.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
    line = Border(bottom=Side("thin", color="B9CFC2"))
    for row in board.iter_rows(max_col=2):
        label, value = row
        if label.value is None:
            continue
        top = label.row <= 2
        board.row_dimensions[label.row].height = 44 if top else 30
        for cell in row:
            cell.fill = PatternFill("solid", fgColor=GREEN if top else PALE)
            cell.font = Font(name="Calibri", size=(22 if cell is value else 14) if top else 14, bold=cell is value, color=(GOLD if cell is value else "FFFFFF") if top else INK)
            cell.alignment = Alignment(vertical="center", horizontal="right" if cell is value else "left", indent=1)
            cell.border = line
        value.number_format = "#,##0" if "!D:D" in str(value.value) else RUPEES

    for chart in board._charts:
        chart.title, chart.legend, chart.gapWidth = "Sales by region", None, 60
        chart.width, chart.height = 12, 8.3
        chart.x_axis.delete, chart.y_axis.delete, chart.y_axis.majorGridlines = False, True, None
        chart.y_axis.scaling.min = 0
        for s in chart.series:
            s.graphicalProperties = GraphicalProperties(solidFill=GREEN)
            s.dLbls = DataLabelList(showVal=True, showSerName=False, showCatName=False, showLegendKey=False, numFmt=RUPEES)
