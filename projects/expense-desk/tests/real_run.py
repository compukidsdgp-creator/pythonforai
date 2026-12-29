"""The experiment of the video, with the real model: 1 the AI adds up by itself, 2 the AI writes formulas, 3 the AI sorts notes.
Prints everything in short lines and writes real_run.json. LibreOffice calculates the formulas (calc.py), first on 6 rows, then on 80."""
import json, re, sys, time
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path[:0] = [str(R), str(R / "tests")]
import desk, make_claims
import calc
from asks import ASKS, BETTER, MINI, SHEET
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
big, mini = [r(C) for _, r in ASKS], [r(MINI) for _, r in ASKS]; nice = lambda x: round(x, 2) if isinstance(x, float) else x
for kind, rules in (("formulas", SHEET), ("better", BETTER)):
    talk = [[{"role": "system", "content": rules}, {"role": "user", "content": q}] for q, _ in ASKS]; rounds = []
    raws = [desk.ask(m).strip() for m in talk]
    for go in range(3):
        small, full = calc.run(raws, MINI, mini), calc.run(raws, C, big)
        rounds.append([{"ask": q, "raw": r, "mini": s[1], "mini_ok": s[0], "mini_want": nice(mw), "got": f[1], "ok": f[0], "want": nice(w)} for (q, _), r, s, f, mw, w in zip(ASKS, raws, small, full, mini, big)])
        print("ROUND", kind, go, "right on 80 rows:", sum(x["ok"] for x in rounds[-1]), "| passes the 6-row test:", sum(x["mini_ok"] for x in rounds[-1]), "| wrong but passes:", sum(x["mini_ok"] and not x["ok"] for x in rounds[-1]))
        for x in rounds[-1]: print("  ", "OK " if x["ok"] else "BAD", "mini ok " if x["mini_ok"] else "mini BAD", json.dumps(x, ensure_ascii=False), flush=True)
        if go == 2 or all(x["mini_ok"] for x in rounds[-1]): break
        for k, x in enumerate(rounds[-1]):
            if not x["mini_ok"]:
                talk[k] += [{"role": "assistant", "content": raws[k]}, {"role": "user", "content": f"I tried it on a small test sheet. Your formula shows {x['mini']}. The right answer is {x['mini_want']}. Find your mistake and reply with a different formula only."}]; raws[k] = desk.ask(talk[k]).strip()
    out[kind] = rounds
make_claims.main(R / "claims.xlsx"); t = time.time(); heads = desk.main(R / "claims.xlsx"); out["sort_seconds"] = round(time.time() - t)
out["heads"] = heads; out["wrong"] = [[i + 2, c[2], c[4], h, c[3]] for i, (c, h) in enumerate(zip(C, heads)) if c[4] != h]
print("SORT", sum(c[4] == h for c, h in zip(C, heads)), "of", len(C), out["sort_seconds"], "s")
for w in out["wrong"]: print("WRONG", json.dumps(w, ensure_ascii=False))
name = "real_run.json" if desk.MODEL == "qwen3.5:4b" else "real_run-" + re.sub(r"\W+", "-", desk.MODEL) + ".json"
(R / "tests" / name).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8"); (R / "tests/_last.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
