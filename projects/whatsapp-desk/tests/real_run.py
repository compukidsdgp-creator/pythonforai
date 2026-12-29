"""The real run of the video: which answer does the AI pick for 40 messages? Needs Ollama."""
import json, sys, time
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path[:0] = [str(R), str(R / "tests")]
import bot
from messages import MESSAGES
real = bot.requests.post
def cpu(*a, json, **k): json["options"]["num_gpu"] = 0; return real(*a, json=json, **k)
bot.requests.post = cpu
A = bot.answers(); bot.pick("hello", A)
out = {"model": bot.MODEL, "day": time.strftime("%Y-%m-%d"), "rows": []}
for text, ours in MESSAGES:
    t = time.time(); n = bot.pick(text, A); out["rows"].append({"text": text, "ours": ours, "ai": n, "s": round(time.time() - t, 1)})
    print("ok   " if n == ours else "WRONG" if n else "to a person", ours, n, out["rows"][-1]["s"], text, flush=True)
r = out["rows"]
print("RIGHT", sum(x["ai"] == x["ours"] for x in r), "of", len(r), "| WRONG ANSWER SENT", sum(x["ai"] not in (0, x["ours"]) for x in r), "| NEEDLESSLY TO A PERSON", sum(x["ai"] == 0 != x["ours"] for x in r), "| MEDIAN", sorted(x["s"] for x in r)[len(r) // 2], "s")
(R / "tests/real_run.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
