"""Is your dashboard right?   python check_me.py
It starts your program in a copy of this folder, reads the Excel file, and calculates every formula a second time."""
import csv
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from openpyxl import load_workbook

HERE = Path(__file__).resolve().parent


def more_sales(file):
    """Two more sales, with regions and products that are in the list already. So the check works with your own data, too."""
    text = file.read_text(encoding="utf-8-sig").rstrip() + "\n"
    rows = list(csv.DictReader(text.splitlines()))
    a, b = (rows[0], rows[-1]) if rows else ({}, {})
    for day, r, units, price in (("2026-12-30", a, 7, 52000), ("2026-12-31", b, 5, 19000)):
        text += f"{day},{r.get('Region', 'North')},{r.get('Product', 'Laptop')},{units},{price}\n"
    file.write_text(text, encoding="utf-8", newline="") if sys.version_info >= (3, 10) else file.write_bytes(text.encode("utf-8"))


def run(here):
    """Starts my_dashboard.py in a copy, with two more sales in the data. So a number that somebody typed is found."""
    work = Path(tempfile.mkdtemp()) / "kit"
    work.mkdir()
    for f in here.iterdir():
        if f.suffix == ".py" or f.name == "data":
            (shutil.copytree if f.is_dir() else shutil.copy)(f, work / f.name)
    more_sales(work / "data/sales.csv")
    try:
        r = subprocess.run([sys.executable, "my_dashboard.py"], cwd=work, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
    except subprocess.TimeoutExpired:
        return None, work, "The program does not stop by itself"
    if r.returncode:
        return None, work, (r.stderr.strip().split("\n") or ["?"])[-1]
    if not (work / "dashboard.xlsx").exists():
        return None, work, 'wb.save("dashboard.xlsx") is missing'
    return load_workbook(work / "dashboard.xlsx"), work, ""


class Sheets:
    """A very small Excel: it knows SUM of a column, SUMIFS with one condition and D2*E2. Text in a column counts as nothing in a SUM, as in Excel."""

    def __init__(self, wb):
        self.wb, self.seen = wb, {}

    def cells(self, here, ref):
        sheet, _, area = ref.replace("$", "").rpartition("!")
        ws = self.wb[sheet.strip("'") or here]
        if not re.fullmatch(r"[A-Z]+:[A-Z]+|[A-Z]+\d+(:[A-Z]+\d+)?", area):
            raise ValueError(ref)                                            # Sales!D is no address
        if m := re.fullmatch(r"([A-Z]+):([A-Z]+)", area):
            area = f"{m[1]}1:{m[2]}{ws.max_row}"
        found = ws[area]
        return ws.title, [c for row in found for c in row] if isinstance(found, tuple) else [found]

    def value(self, sheet, cell):
        k = (sheet, cell.coordinate)
        if k not in self.seen:
            v = cell.value
            self.seen[k] = self.formula(sheet, v[1:]) if isinstance(v, str) and v.startswith("=") else v
        return self.seen[k]

    def formula(self, sheet, f):
        f = f.replace(" ", "")
        number = lambda v: v if isinstance(v, (int, float)) else 0
        if m := re.fullmatch(r"SUM\(([^(),]+)\)", f, re.I):
            name, cells = self.cells(sheet, m[1])
            return sum(number(self.value(name, c)) for c in cells)
        if m := re.fullmatch(r"SUMIFS\(([^(),]+),([^(),]+),([^(),]+)\)", f, re.I):
            (a, add), (b, where) = self.cells(sheet, m[1]), self.cells(sheet, m[2])
            want = m[3].strip('"') if m[3].startswith('"') else self.value(*[(n, c[0]) for n, c in [self.cells(sheet, m[3])]][0])
            if len(add) != len(where):
                return "#VALUE!"
            return sum(number(self.value(a, x)) for x, y in zip(add, where) if str(self.value(b, y)).lower() == str(want).lower())
        if m := re.fullmatch(r"SUMIF\(([^(),]+),([^(),]+),([^(),]+)\)", f, re.I):
            return self.formula(sheet, f"SUMIFS({m[3]},{m[1]},{m[2]})")
        if re.fullmatch(r"[A-Z]+\d+(\+[A-Z]+\d+)+", f):
            return sum(number(self.value(sheet, self.wb[sheet][c])) for c in f.split("+"))
        if m := re.fullmatch(r"PRODUCT\(([A-Z]+\d+)[:,]([A-Z]+\d+)\)", f, re.I):
            return self.formula(sheet, f"{m[1]}*{m[2]}")
        if m := re.fullmatch(r"([A-Z]+\d+)\*([A-Z]+\d+)", f):
            try:
                return float(self.value(sheet, self.wb[sheet][m[1]])) * float(self.value(sheet, self.wb[sheet][m[2]]))
            except (TypeError, ValueError):
                return "#VALUE!"
        return None


def results(here=HERE):
    """[(what, right?, hint)]"""
    here = Path(here)
    wb, work, why = run(here) if (here / "my_dashboard.py").exists() else (None, here, "The file my_dashboard.py is not in this folder")
    names = ["Your program makes dashboard.xlsx", "All sales are in the sheet Sales", "Revenue is a formula in every row", "The four regions are right", "Total sales and units are right", "The chart shows the four regions", "CHALLENGE: the sales of every product"]
    if not wb:
        return [(names[0], False, why)] + [(n, False, "First repair the line above") for n in names[1:]]
    with open(work / "data/sales.csv", newline="", encoding="utf-8") as f:
        data = list(csv.DictReader(f))
    money = lambda key, name: sum(float(r["Units"]) * float(r["Price"]) for r in data if r[key] == name)
    sales = wb["Sales"] if "Sales" in wb.sheetnames else None
    board = wb["Dashboard"] if "Dashboard" in wb.sheetnames else None
    x = Sheets(wb)

    def beside(name):
        """The cell on the right of the cell with this text."""
        for row in board.iter_rows() if board else []:
            for c in row:
                if str(c.value).strip().rstrip(":").strip().lower() == name.lower():
                    return board.cell(c.row, c.column + 1)

    def right(name, want):
        c = beside(name)
        if c is None or not str(c.value).startswith("="):
            return False
        try:
            v = x.value("Dashboard", c)
        except (KeyError, ValueError, TypeError, AttributeError, RecursionError):
            return False
        return isinstance(v, (int, float)) and abs(v - want) < .5

    def same(v, w):
        """24, 24.0 and "24" are the same sale."""
        try:
            return str(v) == w or float(v) == float(w)
        except (TypeError, ValueError):
            return False

    rows = sales and [[c.value for c in r] for r in sales.iter_rows(min_row=2)]
    full = bool(rows) and len(rows) == len(data) and all(all(same(v, w) for v, w in zip(a, b.values())) for a, b in zip(rows, data))
    revenue = bool(rows) and sales["F1"].value == "Revenue" and all(len(r) > 5 and str(r[5]).replace(" ", "") in (f"=D{i}*E{i}", f"=E{i}*D{i}", f"=PRODUCT(D{i}:E{i})", f"=PRODUCT(D{i},E{i})") for i, r in enumerate(rows, 2))
    regions, products = sorted({r["Region"] for r in data}), sorted({r["Product"] for r in data})
    bad = [r for r in regions if not right(r, money("Region", r))]
    units = right("Units sold", sum(float(r["Units"]) for r in data))
    total = right("Total sales", sum(float(r["Units"]) * float(r["Price"]) for r in data))
    chart = False
    for c in board._charts if board else []:
        for s in c.series:
            try:
                (n, a), (m, b) = x.cells("Dashboard", s.cat.numRef.f if s.cat.numRef else s.cat.strRef.f), x.cells("Dashboard", s.val.numRef.f)
                chart |= n == m == "Dashboard" and sorted(str(v.value) for v in a) == regions and [v.row for v in a] == [v.row for v in b] and all(v.column == w.column + 1 for v, w in zip(b, a))
            except (AttributeError, KeyError, ValueError, TypeError):
                pass
    text = bool(rows) and isinstance(rows[0][3], str)
    return [(names[0], True, ""), (names[1], full, 'ws.title = "Sales", and ws.append(...) inside the for loop'), (names[2], revenue, 'ws.append(row + [f"=D{n}*E{n}"]) and ws["F1"] = "Revenue"'),
            (names[3], board is not None and not bad, "Look at " + ", ".join(bad[:4]) + ": =SUMIFS(Sales!F:F, Sales!B:B, A5) must be beside the name"),
            (names[4], units and total, "The units are text. Excel does not add text: row[3:] = map(int, row[3:])" if text else 'In A1 "Total sales", in A2 "Units sold", the formulas beside them'),
            (names[5], chart, "Names from A5:A8, numbers from B5:B8"), (names[6], board is not None and all(right(p, money("Product", p)) for p in products), ", ".join(products) + ": like the regions, but the product is in column C")]


def main(here=HERE):
    print("\n  Checking your dashboard, with two more sales in the data\n")
    done = []
    for what, ok, hint in results(here):
        done.append(bool(ok))
        print(f"  [{'x' if ok else ' '}] {what}" + ("" if ok else f"\n      HINT: {hint}"))
    print(f"\n  {sum(done)} of 7." + (" Your dashboard is right." if all(done[:6]) else " Repair the first empty box.") + (" And the challenge, too!" if all(done) else "") + "\n")
    return 0 if all(done[:6]) else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(*sys.argv[1:2]))
