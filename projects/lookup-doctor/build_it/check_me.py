"""Is your work right?   python check_me.py
It reads the formulas in shop.xlsx and calculates them itself, and it tries your my_doctor.py with one more file that you have never seen."""
import random
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.utils import column_index_from_string as number

HERE = Path(__file__).resolve().parent
NAMES = ["VLOOKUP with FALSE, in all five rows", "INDEX-MATCH, in all five rows", "XLOOKUP, in all five rows", "After a new column in Prices two ways are still right",
         "my_doctor.py finds every VLOOKUP", "my_doctor.py warns where FALSE is missing", "CHALLENGE: the last price of K107, in the sheet Bought"]
AREA = r"(?:'?([^'!,()]+)'?!)?\$?([A-Z]+)\$?(\d*):\$?([A-Z]+)\$?(\d*)"


def parts(f):
    """What stands between the commas of a formula, without the brackets inside."""
    out, deep, text = [""], 0, False
    for c in f:
        text ^= c == '"'
        deep += 0 if text else (c == "(") - (c == ")")
        if c in ",;" and not deep and not text:
            out.append("")
        else:
            out[-1] += c
    return [x.strip() for x in out]


def clean(formula):
    """The formula as it was typed, without IFERROR around it."""
    f = re.sub(r"_xlfn\.|_xlws\.", "", str(formula or ""), flags=re.I).strip()
    f = re.sub(r"^=\s*\+\s*", "=", f)
    m = re.fullmatch(r"=\s*IFERROR\s*\((.*)\)", f, re.I | re.S)
    return "=" + parts(m[1])[0] if m else f


class Book:
    """Calculates the three kinds of lookup."""

    def __init__(self, book):
        self.book = book

    def area(self, here, ref):
        m = re.fullmatch(AREA, ref, re.I)
        if not m:
            raise ValueError(ref)
        ws = self.book[m[1] or here]
        first, last = int(m[3] or 1), int(m[5] or ws.max_row)
        return [[ws.cell(r, c).value for c in range(number(m[2].upper()), number(m[4].upper()) + 1)] for r in range(first, last + 1)]

    def one(self, here, x):
        if m := re.fullmatch(r"TRIM\s*\((.*)\)", x, re.I | re.S):
            return str(self.one(here, m[1].strip())).strip()
        if x.startswith('"'):
            return x.strip('"')
        m = re.fullmatch(r"(?:'?([^'!]+)'?!)?\$?([A-Z]+)\$?(\d+)", x, re.I)
        return self.book[m[1] or here][f"{m[2]}{m[3]}".upper()].value if m else float(x)

    def count(self, here, x):
        m = re.fullmatch(r"COLUMN\s*\(\s*(?:'?[^'!]+'?!)?\$?([A-Z]+).*\)", x, re.I)
        return number(m[1].upper()) if m else int(x)

    def last_price(self, formula):
        """The challenge: K107, in the sheet Bought, from the bottom up."""
        m = re.fullmatch(r"=\s*XLOOKUP\s*\((.*)\)", clean(formula), re.I | re.S)
        p = parts(m[1]) if m else []
        columns = [re.fullmatch(AREA, x, re.I) for x in p[1:3]]
        return len(p) > 5 and p[5] == "-1" and all(c and (c[1] or "Bought") == "Bought" and c[2].upper() == c[4].upper() == k for c, k in zip(columns, "BC")) and self.one("Bought", p[0]) == "K107" and self.value("Bought", formula)[2] == 128

    def value(self, here, formula):
        """(kind, exact match?, result)"""
        f = clean(formula)
        m = re.fullmatch(r"=\s*(VLOOKUP|INDEX|XLOOKUP)\s*\((.*)\)", f, re.I | re.S)
        if not m:
            return "", False, None
        kind, p = m[1].upper(), parts(m[2])
        same = lambda a, b: str(a).strip().lower() == str(b).strip().lower()
        try:
            if kind == "VLOOKUP":
                exact, t, want = len(p) > 3 and p[3].upper().rstrip("()") in ("FALSE", "0", ""), self.area(here, p[1]), self.one(here, p[0])
                return kind, exact, next((r[self.count(here, p[2]) - 1] for r in t if same(r[0], want)), None) if exact else None
            if kind == "INDEX":
                k = re.fullmatch(r"MATCH\s*\((.*)\)", p[1], re.I | re.S)
                q = parts(k[1])
                row = next((i for i, r in enumerate(self.area(here, q[1])) if same(r[0], self.one(here, q[0]))), None)
                exact = len(q) > 2 and q[2].upper().rstrip("()") in ("0", "FALSE", "")
                return kind, exact, self.area(here, p[0])[row][int(p[2]) - 1 if len(p) > 2 and p[2] else 0] if exact and row is not None else None
            want, where, give = self.one(here, p[0]), self.area(here, p[1]), self.area(here, p[2])
            hits = [g[0] for w, g in zip(where, give) if same(w[0], want)]
            return kind, len(p) < 5 or p[4] in ("", "0"), (hits[-1] if len(p) > 5 and p[5] == "-1" else hits[0]) if hits and len(where) == len(give) else None
        except (KeyError, IndexError, ValueError, TypeError, AttributeError):
            return kind, False, None


def sheet_part(here):
    """The first four answers and the challenge, from shop.xlsx."""
    f = here / "shop.xlsx"
    if not f.exists():
        return [(False, "shop.xlsx is not in this folder")] * 4 + [(False, "shop.xlsx is not in this folder")]
    book = load_workbook(f)
    if not {"Bill", "Prices", "Bought"} <= set(book.sheetnames):
        return [(False, "The sheets Bill, Prices and Bought must keep their names")] * 5
    x, bill, prices = Book(book), book["Bill"], book["Prices"]
    head = {str(c.value).strip(): c.column for c in prices[1]}
    right = {prices.cell(r, 1).value: prices.cell(r, head.get("Selling price", 5)).value for r in range(2, prices.max_row + 1)}
    bought = {prices.cell(r, 1).value: prices.cell(r, head.get("Buying price", 4)).value for r in range(2, prices.max_row + 1)}
    got = {c: [x.value("Bill", bill[f"{c}{r}"].value) for r in range(2, 7)] for c in "CDE"}
    good = {c: [v[2] is not None and v[2] == right.get(bill[f"A{r}"].value) and v[1] for r, v in zip(range(2, 7), got[c])] for c in "CDE"}
    kind = lambda c, k: all(v[0] == k and v[1] for v in got[c])
    new = head.get("Selling price", 0) > 5
    rows = lambda c, k: ", ".join(f"{c}{r}" for r, v in zip(range(2, 7), got[c]) if v[0] != k or not v[1])
    save = " Have you saved the file?"
    near = all(v[2] is not None and v[2] in (right.get(bill[f"A{r}"].value), bought.get(bill[f"A{r}"].value)) for r, v in zip(range(2, 7), got["C"]))      # after a new column VLOOKUP may show the buying price
    gone = [f"A{r}" for r in range(2, 7) if bill[f"A{r}"].value not in right]
    save = f" The code in {gone[0]} is not in Prices: write the old one again." if gone else save
    last = any(x.last_price(c.value) for r in book["Bought"].iter_rows() for c in r)
    return [(kind("C", "VLOOKUP") and (near if new else all(good["C"])), f"Look at {rows('C', 'VLOOKUP') or 'the column number'}: =VLOOKUP(A2,Prices!A:E,5,FALSE)." + save),
            (kind("D", "INDEX") and all(good["D"]), f"Look at {rows('D', 'INDEX') or 'the columns'}: =INDEX(Prices!E:E,MATCH(A2,Prices!A:A,0))." + save),
            (kind("E", "XLOOKUP") and all(good["E"]), f"Look at {rows('E', 'XLOOKUP') or 'the columns'}: =XLOOKUP(A2,Prices!A:A,Prices!E:E)." + save),
            (new and all(good["D"]) and all(good["E"]), "Put a new column between Item and Pack in the sheet Prices." + save if not new else "First repair the line above"),
            (last, 'XLOOKUP("K107", ...) with two more parts at the end: 0, and -1 for "search from the end"')]


def doctor_part(here):
    """(finds all?, hint), (warns right?, hint)"""
    if not (here / "my_doctor.py").exists():
        return [(False, "The file my_doctor.py is not in this folder")] * 2
    work = Path(tempfile.mkdtemp()) / "kit"
    work.mkdir()
    shutil.copy(here / "my_doctor.py", work)
    shutil.copytree(here / "office", work / "office", ignore=shutil.ignore_patterns("~$*", ".~*"))
    b = Workbook()                                                           # a file that nobody has seen
    b.active.title = "Rates"
    for r in random.sample(range(2, 40), 7):
        b.active[f"F{r}"] = f"=VLOOKUP(A{r},Prices!A:E,5{random.choice(['', ',FALSE'])})"
    b.active["H50"] = "=vlookup(A50,Prices!A:E,5)"
    b.active["A1"] = "=SUM(B1:B9)"
    b.save(work / "office/new_rates.xlsx")
    want = {(f.name, c.coordinate): "FALSE" not in c.value.upper() for f in (work / "office").glob("*.xlsx") for s in load_workbook(f) for r in s.iter_rows() for c in r if "VLOOKUP(" in str(c.value).upper()}
    try:
        r = subprocess.run([sys.executable, "my_doctor.py"], cwd=work, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
    except subprocess.TimeoutExpired:
        return [(False, "The program does not stop by itself")] * 2
    if r.returncode:
        return [(False, (r.stderr.strip().split("\n") or ["?"])[-1])] * 2
    said = {}
    for line in r.stdout.splitlines():
        for f, c in want:
            if f in line and re.search(rf"\b{c}\b", line):
                said[f, c] = "FALSE" in line.upper()
    lines = [x for x in r.stdout.splitlines() if ".xlsx" in x]
    all_found = len(said) == len(want) == len(lines)
    return [(all_found, f"It must print one line for each VLOOKUP, with file.name and cell.coordinate. Found {len(said)} of {len(want)}, in {len(lines)} lines"),
            (all_found and said == want, 'The word FALSE must be in the line only where FALSE is missing in the formula: if "FALSE" not in formula:')]


def results(here=HERE):
    """[(what, right?, hint)]"""
    here = Path(here)
    s, d = sheet_part(here), doctor_part(here)
    return [(n, bool(ok), hint) for n, (ok, hint) in zip(NAMES, [*s[:4], *d, s[4]])]


def main(here=HERE):
    print("\n  Checking shop.xlsx and my_doctor.py\n")
    done = []
    for what, ok, hint in results(here):
        done.append(ok)
        print(f"  [{'x' if ok else ' '}] {what}" + ("" if ok else f"\n      HINT: {hint}"))
    print(f"\n  {sum(done)} of 7." + (" Your work is right." if all(done[:6]) else " Repair the first empty box.") + (" And the challenge, too!" if all(done) else "") + "\n")
    return 0 if all(done[:6]) else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(*sys.argv[1:2]))
