"""Saves one small decision from the admin: an email marked sent, a page marked as requested on Google, or a language of a video.
Env: KIND (promote | indexing | language), KEY, VALUE. Used by the "Admin: save" workflow."""
import json, os, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VALUES = {"promote": {"sent", "replied", "stop", "undo"}, "indexing": {"requested", "undo"}, "language": {"add", "skip", "done", "undo"}}


def save(root, kind, key, value, day):
    if value not in VALUES.get(kind, ()): raise ValueError("unknown value")
    if kind == "promote":
        rid, _, mail = key.partition("/")
        ids = {r["id"] for r in json.loads((root / "promote/recipients.json").read_text(encoding="utf-8"))}
        mails = {m["id"] for m in json.loads((root / "promote/emails.json").read_text(encoding="utf-8"))}
        guide = mail.startswith("guide-") and (root / "blog/posts" / mail[6:] / "post.json").exists() and "/" not in mail
        if rid not in ids or not (mail in mails or guide): raise ValueError("unknown recipient or email")
        f = root / "promote/status.json"
    elif kind == "language":                   # key: <video id>/en|bn/pick (add, skip) or /done (done)
        vid, lang, what = (key.split("/") + ["", ""])[:3]
        if key.count("/") != 2 or lang not in ("en", "bn") or value not in {"pick": ("add", "skip", "undo"), "done": ("done", "undo")}.get(what, ()): raise ValueError("unknown language choice")
        if vid not in {v["id"] for v in json.loads((root / "posting/plan.json").read_text(encoding="utf-8"))["longs"]}: raise ValueError("unknown video")
        f = root / "posting/language_status.json"
    else:
        if f"<loc>{key}</loc>" not in (root / "website/sitemap.xml").read_text(encoding="utf-8"): raise ValueError("unknown page")
        f = root / "seo/requests.json"
    d = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    if value == "undo": d.pop(key, None)
    else: d[key] = {"s": value, "d": day}
    f.write_text(json.dumps(d, indent=1, sort_keys=True) + "\n", encoding="utf-8"); return f


if __name__ == "__main__":
    day = datetime.now(timezone(timedelta(hours=5, minutes=30))).date().isoformat()
    try: save(ROOT, os.environ["KIND"], os.environ["KEY"], os.environ["VALUE"], day)
    except ValueError as e: sys.exit(f"Not changed: {e}")
