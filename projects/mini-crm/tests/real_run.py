"""The real run of the video: the real AI model writes the three lines for every customer with a deal.
Needs Ollama."""
import json, sys, tempfile, time
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))
import brief, crm, practice
real = brief.requests.post
def cpu(*a, json, **k): json["options"]["num_gpu"] = 0; return real(*a, json=json, **k)
brief.requests.post = cpu
con = crm.connect(Path(tempfile.mkdtemp()) / "shop.db"); practice.fill(con)
crm.join(con, 1, 2); crm.join(con, 1, 3)
out = {"model": brief.MODEL, "day": time.strftime("%Y-%m-%d"), "briefs": []}
brief.think("hello")
for c in crm.find(con):
    if not crm.deals(con, c["id"]): continue
    t, text = time.time(), brief.text(con, c["id"]); raw = brief.think(text); s = round(time.time() - t, 1); good, bad = brief.check(raw, text)
    out["briefs"].append({"name": c["name"], "s": s, "raw": raw, "thrown_away": list(bad)}); print(json.dumps(out["briefs"][-1], ensure_ascii=False), flush=True); print("   ", text.replace("\n", "\n    "), flush=True)
print("LINES", sum(len(b["raw"]) for b in out["briefs"]), "THROWN", sum(len(b["thrown_away"]) for b in out["briefs"]))
(R / "tests/real_run.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
