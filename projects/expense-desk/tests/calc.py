"""Puts the AI's formulas into the sheet, lets LibreOffice calculate them, and compares with Python. Needs LibreOffice."""
import json, subprocess, sys
from datetime import date
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path[:0] = [str(R), str(R / "tests")]
import desk, make_claims
from asks import ASKS
from openpyxl import load_workbook
D = json.loads((R / "tests/real_run.json").read_text(encoding="utf-8")); C = make_claims.claims(); tmp = R / "tests/_calc.xlsx"
desk.write([[d, n, t, a] for d, n, t, a, _ in C], [c[4] for c in C], tmp)
wb = load_workbook(tmp); ws = wb["Clean"]; new = {"MAXIFS", "MINIFS", "UNIQUE", "XLOOKUP", "FILTER", "TEXTJOIN", "CONCAT", "SORT", "IFS", "LET"}
import re
for i, f in enumerate(D["formulas"]):
    text = f["raw"].strip().strip("`").strip(); s = wb.create_sheet(f"Q{i + 1}")
    text = re.sub(r"\b([A-Z]+)\(", lambda m: ("_xlfn." if m[1] in new else "") + m[1] + "(", text)
    if text.startswith("="): ws[f"H{i + 2}"] = text
for n in [s for s in wb.sheetnames if s.startswith("Q")]: del wb[n]
wb.save(tmp); subprocess.run(["soffice", "--headless", "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", str(R / "tests/_out"), str(tmp)], check=True, capture_output=True, timeout=180)
v = load_workbook(R / "tests/_out/_calc.xlsx", data_only=True); ok = 0
for i, ((q, right), f) in enumerate(zip(ASKS, D["formulas"])):
    want, got = right(C), v["Clean"][f"H{i + 2}"].value
    good = abs(want - got) < .01 if isinstance(want, (int, float)) and isinstance(got, (int, float)) else want == got
    f.update(want=want if isinstance(want, str) else round(want, 2), got=got if isinstance(got, (int, float, str)) else str(got), ok=good); ok += good; print("OK " if good else "BAD", q, "|", f["raw"], "|", got, "| right:", want)
D["formulas_ok"] = ok; print("FORMULAS", ok, "of", len(ASKS))
(R / "tests/real_run.json").write_text(json.dumps(D, ensure_ascii=False, indent=1), encoding="utf-8"); tmp.unlink()
