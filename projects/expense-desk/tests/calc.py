"""Lets LibreOffice calculate the AI's formulas. Every formula is tried twice, as a normal and as an array formula,
because Excel 365 handles arrays by itself. One right answer is enough."""
import re, subprocess, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path[:0] = [str(R), str(R / "tests")]
import desk
from openpyxl import load_workbook
from openpyxl.worksheet.formula import ArrayFormula
NEW = {"MAXIFS", "MINIFS", "UNIQUE", "XLOOKUP", "FILTER", "TEXTJOIN", "CONCAT", "SORT", "IFS", "LET", "CHOOSECOLS", "TAKE", "SORTBY"}
num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
same = lambda a, b: abs(a - b) < .01 if num(a) and num(b) else a == b


def run(raws, rows, wants):
    """[(right?, value shown)] of every formula on these rows."""
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "c.xlsx"; desk.write([[a, n, t, m] for a, n, t, m, _ in rows], [r[4] for r in rows], f); wb = load_workbook(f); ws = wb["Clean"]
        for i, raw in enumerate(raws):
            text = re.sub(r"\b([A-Z]+)\(", lambda m: ("_xlfn." if m[1] in NEW else "") + m[1] + "(", re.sub(r"(?<=[A-Z$])81\b", str(len(rows) + 1), raw.strip().strip("`").strip()))
            if text.startswith("="): ws[f"L{i + 2}"] = text; ws[f"M{i + 2}"] = ArrayFormula(f"M{i + 2}", text)
        wb.save(f); subprocess.run(["soffice", "--headless", "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", d + "/o", str(f)], check=True, capture_output=True, timeout=180)
        v = load_workbook(d + "/o/c.xlsx", data_only=True)["Clean"]; out = []
        for i, w in enumerate(wants):
            got = [v[f"{c}{i + 2}"].value for c in "LM"]; ok = [same(w, g) for g in got]; g = got[ok.index(True)] if any(ok) else got[0]; out.append((any(ok), round(g, 2) if num(g) else str(g)))
        return out
