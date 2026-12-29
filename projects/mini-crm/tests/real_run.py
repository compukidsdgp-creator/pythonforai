"""The real run of the video: does the AI point at the notes that the owner must not miss? Needs Ollama."""
import json, sys, time
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path[:0] = [str(R), str(R / "tests")]
import brief
from long_stories import STORIES
real = brief.requests.post
def cpu(*a, json, **k): json["options"]["num_gpu"] = 0; return real(*a, json=json, **k)
brief.requests.post = cpu
brief.think(["hello", "wants a saree"])
out = {"model": brief.MODEL, "day": time.strftime("%Y-%m-%d"), "stories": []}
for name, ours, lines in STORIES:
    t = time.time(); raw = brief.think(lines); got = brief.check(raw, len(lines))
    out["stories"].append({"name": name, "ours": ours, "ai": got, "s": round(time.time() - t, 1)}); print(json.dumps({**out["stories"][-1], "raw": raw}), [lines[n - 1] for n in got], flush=True)
hit = sum(n in s["ai"] for s in out["stories"] for n in s["ours"]); print("FOUND", hit, "of", sum(len(s["ours"]) for s in out["stories"]), "BOTH", sum(set(s["ours"]) <= set(s["ai"]) for s in out["stories"]), "of", len(STORIES))
(R / "tests/real_run.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
