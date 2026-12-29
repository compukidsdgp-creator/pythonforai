"""Puts the AI's formulas into the sheet, lets LibreOffice calculate them, and compares with Python. Needs LibreOffice.
Every formula is tried twice, as a normal and as an array formula, because Excel 365 handles arrays by itself. One right answer is enough."""
import json, re, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path[:0] = [str(R), str(R / "tests")]
import desk, make_claims
from asks import ASKS
from openpyxl import load_workbook
from openpyxl.worksheet.formula import ArrayFormula
D = json.loads((R / "tests/real_run.json").read_text(encoding="utf-8")); C = make_claims.claims(); tmp = R / "tests/_calc.xlsx"
NEW = {"MAXIFS", "MINIFS", "UNIQUE", "XLOOKUP", "FILTER", "TEXTJOIN", "CONCAT", "SORT", "IFS", "LET"}
desk.write([[d, n, t, a] for d, n, t, a, _ in C], [c[4] for c in C], tmp); wb = load_workbook(tmp); ws = wb["Clean"]; cols = {"formulas": "HI", "better": "JK"}
for kind, (a, b) in cols.items():
    for i, f in enumerate(D[kind]):
        text = f["raw"].strip().strip("`").strip(); text = re.sub(r"\b([A-Z]+)\(", lambda m: ("_xlfn." if m[1] in NEW else "") + m[1] + "(", text)
        if text.startswith("="): ws[f"{a}{i + 2}"] = text; ws[f"{b}{i + 2}"] = ArrayFormula(f"{b}{i + 2}", text)
wb.save(tmp); subprocess.run(["soffice", "--headless", "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", str(R / "tests/_out"), str(tmp)], check=True, capture_output=True, timeout=180)
v = load_workbook(R / "tests/_out/_calc.xlsx", data_only=True)["Clean"]; num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
for kind, ab in cols.items():
    ok = 0
    for i, ((q, right), f) in enumerate(zip(ASKS, D[kind])):
        want = right(C); got = [v[f"{c}{i + 2}"].value for c in ab]; good = [abs(want - g) < .01 if num(want) and num(g) else want == g for g in got]; g = got[good.index(True)] if any(good) else got[0]
        f.update(want=round(want, 2) if num(want) else want, got=round(g, 2) if num(g) else str(g), ok=any(good), seen=[str(x) for x in got]); ok += any(good); print("OK " if any(good) else "BAD", kind, q, "|", f["raw"], "|", got, "| right:", want)
    D[kind + "_ok"] = ok; print("FORMULAS", kind, ok, "of", len(ASKS))
(R / "tests/real_run.json").write_text(json.dumps(D, ensure_ascii=False, indent=1), encoding="utf-8"); tmp.unlink()
