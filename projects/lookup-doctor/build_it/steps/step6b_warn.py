from pathlib import Path
from openpyxl import load_workbook

for file in sorted(Path("office").glob("*.xlsx")):
    book = load_workbook(file)
    for sheet in book.worksheets:
        for row in sheet:
            for cell in row:
                formula = str(cell.value).upper()
                if "VLOOKUP(" in formula:
                    note = "counts columns"
                    if "FALSE" not in formula:
                        note = "NO FALSE, can be WRONG!"
                    print(file.name, cell.coordinate, note)
