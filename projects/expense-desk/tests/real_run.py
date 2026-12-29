"""The experiment of the video, with the real model: 1 the AI adds up by itself, 2 the AI writes formulas, 3 the AI sorts notes.
Prints everything in short lines and writes real_run.json. LibreOffice calculates the formulas afterwards (calc.py)."""
import json, re, sys, time
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path[:0] = [str(R), str(R / "tests")]
import desk, make_claims
from asks import ASKS, BETTER, SHEET
if len(sys.argv) > 1: desk.MODEL = sys.argv[1]
real = desk.requests.post
def cpu(*a, json, **k): json["options"]["num_gpu"] = 0; return real(*a, json=json, **k)
desk.requests.post = cpu
C = make_claims.claims(); out = {"model": desk.MODEL, "day": time.strftime("%Y-%m-%d"), "sums": [], "formulas": [], "better": []}
for n in (5, 10, 20, 40, 80):
    for seed in (1, 2, 3):
        nums = [c[3] for c in C[:n]]; t = time.time()
        a = desk.ask([{"role": "user", "content": "Add up these amounts. Reply with the total only, one number.\n" + "\n".join(map(str, nums))}], seed=seed)
        m = re.findall(r"\d[\d,]*", a); got = int(m[-1].replace(",", "")) if m else None
        out["sums"].append({"n": n, "right": sum(nums), "ai": got, "raw": a[:80], "s": round(time.time() - t, 1)}); print("SUM", json.dumps(out["sums"][-1], ensure_ascii=False), flush=True)
for kind, rules in (("formulas", SHEET), ("better", BETTER)):
    for q, _ in ASKS:
        t = time.time(); a = desk.ask([{"role": "system", "content": rules}, {"role": "user", "content": q}]).strip()
        out[kind].append({"ask": q, "raw": a, "s": round(time.time() - t, 1)}); print("ASK", kind, json.dumps(out[kind][-1], ensure_ascii=False), flush=True)
make_claims.main(R / "claims.xlsx"); t = time.time(); heads = desk.main(R / "claims.xlsx"); out["sort_seconds"] = round(time.time() - t)
out["heads"] = heads; out["wrong"] = [[i + 2, c[2], c[4], h, c[3]] for i, (c, h) in enumerate(zip(C, heads)) if c[4] != h]
print("SORT", sum(c[4] == h for c, h in zip(C, heads)), "of", len(C), out["sort_seconds"], "s")
for w in out["wrong"]: print("WRONG", json.dumps(w, ensure_ascii=False))
Path(R / "tests/real_run.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
