"""The real run of the video: 30 mails, the kinds and the drafts of the real AI model. Needs Ollama."""
import json, sys, time
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path[:0] = [str(R), str(R / "tests")]
import support
from mails import MAILS
from practice import MAILS as PRACTICE
docs = support.documents(); titles = [t for t, _ in docs]
out = {"model": support.MODEL, "day": time.strftime("%Y-%m-%d"), "rows": [], "practice": []}
def one(subject, text):
    t = time.time(); k = support.kind_of(subject, text); t1 = time.time() - t
    used, a = support.write(subject, text, docs)
    return dict(subject=subject, text=text, kind=k, sort_s=round(t1, 1), draft_s=round(time.time() - t - t1, 1), used=[titles[n - 1] for n in used], answer=a, warnings=support.compare(a, used, docs, f"{subject} {text}"))
for subject, text, kind, may in MAILS:
    r = one(subject, text) | dict(ours=kind, may=sorted(may)); r["used_ok"] = set(r["used"] or [""]) <= set(may); out["rows"].append(r)
    print("kind", "ok   " if r["kind"] == kind else f"WRONG {r['kind']}", kind, "| used", "ok" if r["used_ok"] else "CHECK", r["used"], "|", subject, r["sort_s"], r["draft_s"]); print("     ", r["answer"].replace("\n", " ")); [print("      !!", w) for w in r["warnings"]]; sys.stdout.flush()
for _, name, subject, text in PRACTICE:
    r = one(subject, text) | dict(name=name); out["practice"].append(r)
    print("PRACTICE", name, r["kind"], r["used"]); print("     ", r["answer"].replace("\n", " ")); [print("      !!", w) for w in r["warnings"]]; sys.stdout.flush()
r = out["rows"]
print("KIND RIGHT", sum(x["kind"] == x["ours"] for x in r), "of", len(r), "| PARAGRAPHS OK", sum(x["used_ok"] for x in r), "| WITH WARNING", sum(bool(x["warnings"]) for x in r))
(R / "tests/real_run.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
