"""The real run of the video: 25 requests read by the real AI model. Needs Ollama."""
import json, sys, time
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path[:0] = [str(R), str(R / "tests")]
import quote
from wishes import WISHES
names = list(quote.price_list()); out = {"model": quote.MODEL, "day": time.strftime("%Y-%m-%d"), "rows": []}
for text, want, lines, when in WISHES:
    t = time.time(); ai = quote.ask(text, names); s = round(time.time() - t, 1); per = {}
    for i in ai["items"]: per[i["product"]] = per.get(i["product"], 0) + i["qty"]
    items, w, bad = quote.check(ai, text)
    table = " | ".join(i["detail"] for i in ai["items"]); right = per == want and len(ai["items"]) == lines and not set(quote.details(text)) - set(quote.details(table))
    out["rows"].append(dict(text=text, want=want, lines=lines, when=when, ai=ai, s=s, right=right, warnings=bad))
    print("ok   " if right else "WRONG", "WARNED" if bad else "silent", s, "|", text, "\n      ", [(i["product"], i["detail"], i["qty"]) for i in ai["items"]], "| when:", ai["needed_by"], "" if ai["needed_by"] == when else f"(we: {when!r})"); [print("       !", b) for b in bad]; sys.stdout.flush()
r = out["rows"]
print("RIGHT", sum(x["right"] for x in r), "of", len(r), "| WRONG AND SILENT", sum(not x["right"] and not x["warnings"] for x in r), "| RIGHT BUT WARNED", sum(x["right"] and bool(x["warnings"]) for x in r))
(R / "tests/real_run.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
