"""The real run for the video: real model, real Wikipedia. Runs on GitHub, prints everything."""
import json, os, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import agent, tools
out = Path("real"); out.mkdir(exist_ok=True)
for m in os.environ["MODELS"].split():
    agent.MODEL = m
    for i, q in enumerate(os.environ["QUESTIONS"].split("|")):
        tools.pages.clear(); tools.notes.clear(); log, t0 = [], time.time(); real = agent.think; raw = []
        def think(messages, with_tools=True):
            t = time.time(); a = real(messages, with_tools); raw.append({"t": round(t - t0, 1), "took": round(time.time() - t, 1), "size": sum(len(str(x)) for x in messages), "answer": a}); return a
        agent.think = think; print("=" * 20, m, flush=True)
        try: r = agent.main(q)
        except Exception as e: r = {"error": repr(e)}; print("ERROR", repr(e), flush=True)
        agent.think = real
        (out / f"{m.replace(':', '-').replace('/', '-')}-{i}.json").write_text(json.dumps({"model": m, "result": r, "raw": raw, "pages": dict(tools.pages)}, ensure_ascii=False, indent=1))
