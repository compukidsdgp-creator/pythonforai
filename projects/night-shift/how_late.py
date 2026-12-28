"""How late does GitHub's own schedule run? Reads the public list of runs, no token needed.
    python how_late.py owner/repo workflow.yml 05:23      (the planned time in UTC, for a job that runs once a day)"""
import json, os, sys, urllib.request
from datetime import datetime, timedelta, timezone


def late(runs, planned, now):
    """[(planned time, minutes late or None)] for every day since the first run. None = it did not run before the next one was due."""
    times = sorted(datetime.fromisoformat(r.replace("Z", "+00:00")) for r in runs)
    if not times:
        return []
    h, m = map(int, planned.split(":"))
    slot = times[0].replace(hour=h, minute=m, second=0, microsecond=0)
    if slot > times[0]:
        slot -= timedelta(days=1)
    out = []
    while slot < now:
        end = slot + timedelta(days=1)
        hit = next((t for t in times if slot <= t < end), None)
        if hit or end <= now:
            out.append((slot, round((hit - slot).total_seconds() / 60) if hit else None))
        slot = end
    return out


def words(minutes):
    return "did not run" if minutes is None else "on time" if minutes < 2 else f"{minutes // 60} h {minutes % 60} min late" if minutes >= 60 else f"{minutes} min late"


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    repo, workflow, planned = sys.argv[1:]
    head = {"User-Agent": "night-shift", **({"Authorization": "Bearer " + os.environ["GH_TOKEN"]} if os.environ.get("GH_TOKEN") else {})}
    url = f"https://api.github.com/repos/{repo}/actions/workflows/{workflow}/runs?event=schedule&per_page=100"
    with urllib.request.urlopen(urllib.request.Request(url, headers=head), timeout=30) as r:
        runs = [x["created_at"] for x in json.load(r)["workflow_runs"]]
    for slot, minutes in late(runs, planned, datetime.now(timezone.utc)):
        print(f"{slot:%d %b, planned %H:%M} UTC: {words(minutes)}")
