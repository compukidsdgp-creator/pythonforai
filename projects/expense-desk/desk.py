"""Expense desk: the AI reads the notes, Excel does the sums.
    python desk.py claims.xlsx
Writes claims-sorted.xlsx. Your own file is never changed. The AI model runs on your computer with Ollama: free, and no row leaves it."""
import json
import re
import sys
import time
from datetime import date, datetime
from pathlib import Path

import requests
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

MODEL = "qwen3.5:4b"
OLLAMA = "http://localhost:11434/api/chat"
HEADS = {"Travel": "cab, fuel, tickets, parking, hotel", "Food": "meals, tea, snacks, drinking water", "Stationery": "paper, pens, ink, printing, copies",
         "Phone and internet": "recharge, SIM, wifi, broadband", "Repairs": "fixing or replacing something broken, service, workers", "Courier": "post, parcel, delivery of papers or goods"}
UNSURE = "Check"
BATCH = 10


def amount(x):
    """'Rs. 1,250/-' -> 1250. Not clear -> None."""
    if isinstance(x, bool) or x is None:
        return None
    if isinstance(x, (int, float)):
        return x
    m = re.fullmatch(r"\s*(?:₹|rs\.?|inr)?\s*(\d[\d,]*(?:\.\d{1,2})?)\s*(?:/-|/=)?\s*", str(x), re.I)
    if not m:
        return None
    n = float(m[1].replace(",", ""))
    return int(n) if n == int(n) else n


def day(x):
    """Day first, the Indian way: 03/10/2026 is 3 October. Not clear -> None."""
    if isinstance(x, datetime):
        return x.date()
    if isinstance(x, date):
        return x
    text = re.sub(r"[./\s]+", "-", str(x or "").strip())
    for f in ("%d-%m-%Y", "%d-%m-%y", "%d-%b-%Y", "%d-%b-%y", "%Y-%m-%d"):
        try:
            return datetime.strptime(text, f).date()
        except ValueError:
            pass
    return None


def ask(messages, schema=None, seed=7):
    body = {"model": MODEL, "messages": messages, "stream": False, "think": False, "options": {"temperature": 0, "seed": seed, "num_ctx": 8192}}
    if schema:
        body["format"] = schema
    r = requests.post(OLLAMA, json=body, timeout=600)
    r.raise_for_status()
    return r.json()["message"]["content"]


def sort_notes(notes):
    """One head for every note. The AI may only choose from the list; anything else becomes 'Check'."""
    options, out = [*HEADS, UNSURE], []
    rules = ("You sort office expense notes. The notes mix English and Hindi. Choose one head for each note:\n"
             + "\n".join(f"- {h}: {w}" for h, w in HEADS.items()) + f"\n- {UNSURE}: you cannot tell from the note")
    for i in range(0, len(notes), BATCH):
        part = notes[i:i + BATCH]
        schema = {"type": "object", "required": [str(n) for n in range(1, len(part) + 1)],
                  "properties": {str(n): {"type": "string", "enum": options} for n in range(1, len(part) + 1)}}
        text = "\n".join(f"{n}. {str(x or '')[:120]}" for n, x in enumerate(part, 1))
        try:
            answer = json.loads(ask([{"role": "system", "content": rules}, {"role": "user", "content": text}], schema))
        except ValueError:
            answer = {}
        out += [answer.get(str(n)) if answer.get(str(n)) in options else UNSURE for n in range(1, len(part) + 1)]
        print(f"  {min(i + BATCH, len(notes))} of {len(notes)} notes read", flush=True)
    return out


def read(path):
    ws = load_workbook(path, data_only=True).worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    head = [str(c or "").strip().lower() for c in rows[0]]
    missing = [c for c in ("date", "name", "note", "amount") if c not in head]
    if missing:
        raise SystemExit(f"The first row needs these headings: Date, Name, Note, Amount. Missing: {', '.join(missing)}")
    at = [head.index(c) for c in ("date", "name", "note", "amount")]
    return [[r[i] for i in at] for r in rows[1:] if any(r[i] not in (None, "") for i in at)]


def safe(x):
    """Text that starts with = must stay text, not become a formula."""
    return "'" + x if isinstance(x, str) and x[:1] in "=+@" else x


def write(rows, heads, path):
    wb = Workbook()
    ws, su = wb.active, wb.create_sheet("Summary")
    ws.title = "Clean"
    ws.append(["Date", "Name", "Note", "Amount", "Head", "As typed"])
    bad = 0
    for (d, name, note, a), head in zip(rows, heads):
        clean, when = amount(a), day(d)
        if clean is None or when is None:
            head, bad = UNSURE, bad + 1
        ws.append([when or safe(d), safe(name), safe(note), clean if clean is not None else safe(a), head, safe(a) if isinstance(a, str) else a])
        if head == UNSURE:
            for c in ws[ws.max_row]:
                c.fill = PatternFill("solid", fgColor="FFF2B3")
    last = ws.max_row
    pick = DataValidation(type="list", formula1='"' + ",".join([*HEADS, UNSURE]) + '"')
    ws.add_data_validation(pick)
    pick.add(f"E2:E{last}")
    su.append(["Head", "Total", "Claims"])
    for h in [*HEADS, UNSURE]:
        n = su.max_row + 1
        su.append([h, f"=SUMIFS(Clean!$D$2:$D${last},Clean!$E$2:$E${last},A{n})", f"=COUNTIFS(Clean!$E$2:$E${last},A{n})"])
    end = su.max_row
    su.append(["All heads", f"=SUM(B2:B{end})", f"=SUM(C2:C{end})"])
    su.append(["All rows", f"=SUM(Clean!$D$2:$D${last})", last - 1])
    su.append(["Same?", f'=IF(ROUND(B{end + 1}-B{end + 2},2)=0,"OK","CHECK")', f'=IF(C{end + 1}=C{end + 2},"OK","CHECK")'])
    for s in (ws, su):
        s.freeze_panes = "A2"
        for c in s[1]:
            c.font = Font(bold=True)
    for r in ws.iter_rows(min_row=2, max_col=1):
        r[0].number_format = "dd/mm/yyyy"
    for s, widths in ((ws, (13, 10, 36, 11, 20, 14)), (su, (20, 12, 10))):
        for col, w in zip("ABCDEF", widths):
            s.column_dimensions[col].width = w
    wb.save(path)
    return bad


def main(path):
    src = Path(path)
    out = src.with_name(src.stem + "-sorted.xlsx")
    t, rows = time.time(), read(src)
    print(f"{len(rows)} claims. The AI reads only the notes, not the names or the amounts.")
    try:
        heads = sort_notes([r[2] for r in rows])
    except requests.ConnectionError:
        raise SystemExit("Ollama is not running. Start it, then run: ollama pull " + MODEL)
    bad = write(rows, heads, out)
    print(f"Written: {out.name}, in {time.time() - t:.0f} seconds")
    print(f"For you to check: {heads.count(UNSURE)} notes the AI was not sure about, {bad} dates or amounts that nobody can read")
    return heads


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Use: python desk.py claims.xlsx")
    main(sys.argv[1])
