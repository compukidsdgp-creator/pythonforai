"""Is your report right?   python check_me.py
It starts your my_report.py in a copy of this folder, with a new list of sales that goes past the 12th of the month. Nothing is sent."""
import json
import random
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date, timedelta
from pathlib import Path

from openpyxl import load_workbook

HERE = Path(__file__).resolve().parent
NAMES = ["Your program runs", "It finds the last day, also after the 12th", "The money of this day is right", "report.xlsx has the products of this day", "The chart has the last 7 days", "send(...) gets the file and your text", "CHALLENGE: the best product is in the text"]
THINGS = {"Notebook": 60, "Pen set": 120, "School bag": 850, "Geometry box": 180, "Water bottle": 240, "Lunch box": 320, "Globe": 455}


def new_list(r):
    """Sales of three weeks over the end of a month, in a mixed order. No two products of the last day have the same money."""
    end = date(2027, r.choice([3, 5, 8, 10]), r.randint(14, 25))
    while True:
        rows = [(end - timedelta(days=d), p, r.randint(1, 30), THINGS[p]) for d in range(21) if d in (0, 1) or r.random() < .8 for p in r.sample(list(THINGS), r.randint(3, 5))]
        twice = next(x for x in rows if x[0] == end)
        rows.append((end, twice[1], r.randint(1, 30), twice[3]))             # one product is sold two times on the last day
        money, units = {}, {}
        for d, p, u, m in rows:
            if d == end:
                money[p], units[p] = money.get(p, 0) + u * m, units.get(p, 0) + u
        best = max(money, key=money.get)
        if len(set(money.values())) == len(money) and units[best] < max(units.values()) and len({d for d, *_ in rows}) > 8:      # most money is not most units
            r.shuffle(rows)
            first = next(x for x in rows if x[0].day < 13)                   # pandas guesses from the first date, and this one can be read in two ways
            rows = [first] + [x for x in rows if x is not first]
            if rows[-1][0] != end:
                return end, rows


def run(here, rows):
    work = Path(tempfile.mkdtemp()) / "kit"
    work.mkdir()
    for f in here.iterdir():
        if f.suffix == ".py" and f.name != "send.py":
            shutil.copy(f, work)
    (work / "sales.csv").write_text("Date,Product,Units,Price\n" + "".join(f"{d:%d/%m/%Y},{p},{u},{m}\n" for d, p, u, m in rows), encoding="utf-8")
    (work / "send.py").write_text("import json\nfrom pathlib import Path\ndef send(file, text):\n    Path('sent.json').write_text(json.dumps([str(file), str(text), Path(file).exists()]), encoding='utf-8')\n", encoding="utf-8")
    try:
        r = subprocess.run([sys.executable, "my_report.py"], cwd=work, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=90)
    except subprocess.TimeoutExpired:
        return work, "", "The program does not stop by itself"
    bad = [x for x in r.stderr.strip().splitlines() if re.match(r"\w*(Error|Exception|Exit)\b", x)]
    return work, r.stdout, ((bad or r.stderr.strip().splitlines() or ["?"])[-1] if r.returncode else "")


def says(text, money):
    return any(int(x) == money for x in re.findall(r"\d+", re.sub(r"(?<=\d),(?=\d)", "", re.sub(r"\.0+\b", "", text))))


def best_is_first(text, today):
    """The best product is in the text, and no other name stands before it."""
    places = {p: text.lower().find(p.lower()) for p in THINGS if p.lower() in text.lower()}
    return bool(places) and len(places) < 3 and min(places, key=places.get) == max(today, key=today.get)


def results(here=HERE, seed=None):
    """[(what, right?, hint)]"""
    here = Path(here)
    if not (here / "my_report.py").exists():
        return [(n, False, "The file my_report.py is not in this folder" if i == 0 else "First repair the line above") for i, n in enumerate(NAMES)]
    end, rows = new_list(random.Random(seed))
    work, out, why = run(here, rows)
    if why:
        why += '. Is format="%d/%m/%Y" in the line with pd.to_datetime?' if "time data" in why or "day" in why.lower() else ""
        return [(n, False, why if i == 0 else "First repair the line above") for i, n in enumerate(NAMES)]
    today = {}
    for d, p, u, m in rows:
        if d == end:
            today[p] = today.get(p, 0) + u * m
    each = {}
    for d, _, u, m in rows:
        each[d] = each.get(d, 0) + u * m
    week = {f"{d:%d %b}": each[d] for d in sorted(each)[-7:]}
    sent = json.loads((work / "sent.json").read_text(encoding="utf-8")) if (work / "sent.json").exists() else None
    text = sent[1] if sent else out
    day = re.search(rf"\b0?{end.day}\b", text) and (f"{end:%B}"[:3].lower() in text.lower() or re.search(rf"\b0?{end.month}\b", text))
    table = {}
    if (work / "report.xlsx").exists():
        table = {str(r[0]): r[1] for r in load_workbook(work / "report.xlsx").active.iter_rows(values_only=True) if len(r) > 1 and r[0]}
    shown = {k: v for k, v in table.items() if k in THINGS}
    days = {k: v for k, v in table.items() if re.fullmatch(r"\d\d \w{3}", k)}
    good = bool(sent) and Path(sent[0]).name == "report.xlsx" and sent[2] and says(sent[1], sum(today.values()))
    return [(NAMES[0], True, ""), (NAMES[1], bool(day), 'pd.to_datetime(sales["Date"], format="%d/%m/%Y"), and last = sales["Date"].max()'),
            (NAMES[2], says(text, sum(today.values())), 'today = sales[sales["Date"] == last], then the sum of its Money'),
            (NAMES[3], shown == today, 'make_excel(days, products, "report.xlsx"), and products comes from today, not from sales'),
            (NAMES[4], days == week, 'days = sales.groupby("Date")["Money"].sum().tail(7)'),
            (NAMES[5], good, 'send("report.xlsx", text) is the last line, after make_excel'),
            (NAMES[6], good and best_is_first(sent[1], today), "products.idxmax() gives the name of the product with the most money. Put it into text")]


def main(here=HERE):
    print("\n  Checking my_report.py with a new list of sales\n")
    done = []
    for what, ok, hint in results(here):
        done.append(bool(ok))
        print(f"  [{'x' if ok else ' '}] {what}" + ("" if ok else f"\n      HINT: {hint}"))
    print(f"\n  {sum(done)} of 7." + (" Your report is right." if all(done[:6]) else " Repair the first empty box.") + (" And the challenge, too!" if all(done) else "") + "\n")
    return 0 if all(done[:6]) else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(*sys.argv[1:2]))
