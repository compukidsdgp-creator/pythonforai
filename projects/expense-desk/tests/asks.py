"""Ten questions in plain words. The AI sees only the headings of the sheet, never a row. 'right' is worked out by Python."""
from datetime import date

SHEET = """An Excel sheet "Clean" has one expense claim in each row. Headings in row 1, data in rows 2 to 81:
A Date (real Excel dates), B Name (text), C Note (text), D Amount (number), E Head (text, for example Travel or Food).
Reply with one Excel formula only. It starts with =. No explanation, no code block."""
BETTER = """You write one formula for Excel 365. The sheet is called Clean. Row 1 holds the headings, the data is in rows 2 to 81.
Column A = Date, real Excel dates
Column B = Name, text
Column C = Note, text
Column D = Amount, number
Column E = Head, text
Two made-up rows: 05/10/2026 | Tina | tea | 40 | Food    and    07/10/2026 | Omar | bus | 900 | Travel
Rules: write every range with the sheet name and rows, like Clean!$D$2:$D$81. For two or more conditions use SUMIFS, COUNTIFS, AVERAGEIFS or MAXIFS: the range to add comes first.
Reply with the formula only. It starts with =. No explanation, no code block."""
ASKS = [
    ("Total amount of the head Travel", lambda R: sum(r[3] for r in R if r[4] == "Travel")),
    ("Number of claims above 1000", lambda R: sum(r[3] > 1000 for r in R)),
    ("Average amount of the head Food", lambda R: (lambda x: sum(x) / len(x))([r[3] for r in R if r[4] == "Food"])),
    ("Total amount claimed by Kabir for the head Food", lambda R: sum(r[3] for r in R if r[1] == "Kabir" and r[4] == "Food")),
    ("Total amount of the head Travel in November 2026", lambda R: sum(r[3] for r in R if r[4] == "Travel" and r[0].month == 11)),
    ("The biggest amount claimed by Asha", lambda R: max(r[3] for r in R if r[1] == "Asha")),
    ("The name of the person who made the single biggest claim", lambda R: max(R, key=lambda r: r[3])[1]),
    ("How many different people made claims", lambda R: len({r[1] for r in R})),
    ("Total amount of all claims dated on a Saturday or Sunday", lambda R: sum(r[3] for r in R if r[0].weekday() > 4)),
    ('For row 2: show "Ask the manager" when the amount is more than 2000, otherwise "OK"', lambda R: "Ask the manager" if R[0][3] > 2000 else "OK"),
]

# The 6-row test: a tiny sheet whose answers you can work out in your head.
MINI = [(date(2026, 11, 2), "Kabir", "tea", 100, "Food"), (date(2026, 11, 7), "Asha", "cab", 3000, "Travel"), (date(2026, 12, 6), "Asha", "bus", 200, "Travel"),
        (date(2026, 11, 10), "Kabir", "lunch", 300, "Food"), (date(2026, 11, 11), "Ravi", "lunch", 50, "Food"), (date(2026, 12, 9), "Kabir", "taxi", 1500, "Travel")]
