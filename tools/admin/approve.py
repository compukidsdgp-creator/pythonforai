"""Records the owner's decision on a finished video in posting/ledger.json.
Env: VIDEO_ID, DECISION (approve | approve_all | undo | pause | resume | lessons).
"lessons" approves the website lessons; VIDEO_ID is then the fingerprint of the set the owner saw.
"approve_all" covers the video and the reels the owner could see. Used only by the "Approve a video" workflow."""
import json, os, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def decide(plan, ledger, vid, decision, day):
    if decision in ("pause", "resume"):
        ledger["paused"] = decision == "pause"
        return "all posting"
    v = next((x for x in plan["longs"] if x["id"] == vid), None)
    if not v:
        raise ValueError("unknown video")
    if not v.get("finished"):
        raise ValueError("this video is not finished yet")
    if decision in ("approve", "approve_all"):
        ledger["approved"].setdefault(vid, day)
        if decision == "approve_all":
            if not ledger["reels_built"].get(vid):
                raise ValueError("its reels are not cut yet")
            ledger.setdefault("reels_approved", {}).setdefault(vid, day)
    elif decision == "undo":
        if any(p["id"] == vid and p["status"] in ("sending", "scheduled", "posted") for p in ledger["posts"]):
            raise ValueError("already scheduled or posted")
        ledger["approved"].pop(vid, None)
        ledger.get("reels_approved", {}).pop(vid, None)
    else:
        raise ValueError("unknown decision")
    return v["title"]


if __name__ == "__main__":
    p = ROOT / "posting/ledger.json"
    plan, ledger = json.loads((ROOT / "posting/plan.json").read_text(encoding="utf-8")), json.loads(p.read_text(encoding="utf-8"))
    day = datetime.now(timezone(timedelta(hours=5, minutes=30))).date().isoformat()
    if os.environ["DECISION"] == "lessons":
        sys.path.insert(0, str(ROOT / "learn")); import release
        try: print(release.approve(ROOT, os.environ["VIDEO_ID"], day))
        except ValueError as e: sys.exit(f"Not changed: {e}")
        sys.exit(0)
    try:
        title = decide(plan, ledger, os.environ["VIDEO_ID"], os.environ["DECISION"], day)
    except ValueError as e:
        sys.exit(f"Not changed: {e}")
    p.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(title)
