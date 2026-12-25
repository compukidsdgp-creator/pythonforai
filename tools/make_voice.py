#!/usr/bin/env python3
"""Voice every new line of a long-video spec on GitHub and bring the clips into the repo.

    python3 tools/longvid_make_voice.py <spec id>

1. dispatches "Rohit voice — <spec>" (Indic Parler-TTS) and, if the spec has {"me": …} lines without a clip,
   "Own voice — <spec>" (IndicF5, commits its own clips);
2. waits for both, then dispatches "Save voice clips" for the Rohit run and waits for it;
3. pulls and checks that every line of the spec now has a clip. Exit code 1 if anything is missing.
Needs gh (authenticated) and a clean checkout of main."""
import json
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "compukidsdgp-creator/pythonforai"
sys.path.insert(0, str(ROOT / "studio"))
import clips as C


def gh(*a):
    return subprocess.run(["gh", *a], capture_output=True, text=True, check=True).stdout


def missing(sid):
    spec = json.loads((ROOT / "studio" / "specs" / f"{sid}.json").read_text(encoding="utf-8"))
    have = {f.stem for f in (ROOT / "studio" / "voice" / sid).glob("*.*")}
    return [(v, k, sc, i) for sc, i, v, t, k in C.items(spec) if k not in have]


def dispatch(wf, title, **inputs):
    since = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    args = ["api", "-X", "POST", f"repos/{REPO}/actions/workflows/{wf}/dispatches", "-f", "ref=main"]
    for k, v in inputs.items():
        args += ["-f", f"inputs[{k}]={v}"]
    gh(*args)
    for _ in range(40):
        time.sleep(6)
        runs = json.loads(gh("run", "list", "-R", REPO, "-w", wf, "-L", "15", "--json", "databaseId,displayTitle,createdAt"))
        for r in runs:
            if r["displayTitle"] == title and r["createdAt"] >= since:
                print(f"[voice] {title}: run {r['databaseId']}", flush=True)
                return r["databaseId"]
    sys.exit(f"[voice] could not find the run for {title}")


def wait(run):
    while True:
        r = json.loads(gh("run", "view", str(run), "-R", REPO, "--json", "status,conclusion"))
        if r["status"] == "completed":
            print(f"[voice] run {run}: {r['conclusion']}", flush=True)
            return r["conclusion"] == "success"
        time.sleep(30)


def main():
    sid = sys.argv[1]
    subprocess.run(["git", "-C", str(ROOT), "pull", "-q", "--rebase", "--autostash"], check=True)
    todo = missing(sid)
    if not todo:
        print("[voice] every line already has a clip"); return
    print(f"[voice] {sid}: {sum(v == 'rohit' for v, *_ in todo)} Rohit line(s), {sum(v == 'me' for v, *_ in todo)} own-voice line(s)")
    rohit = dispatch("voice.yml", f"Rohit voice — {sid}", spec=sid) if any(v == "rohit" for v, *_ in todo) else None
    me = dispatch("myvoice.yml", f"Own voice — {sid}", spec=sid) if any(v == "me" for v, *_ in todo) else None
    ok = True
    if me:
        ok &= wait(me)
    if rohit:
        ok &= wait(rohit)
        save = dispatch("voice-fetch.yml", f"Save voice clips — run {rohit}", run_id=rohit)
        ok &= wait(save)
    time.sleep(5)
    subprocess.run(["git", "-C", str(ROOT), "pull", "-q", "--rebase", "--autostash"], check=True)
    left = missing(sid)
    if left or not ok:
        sys.exit(f"[voice] still missing {len(left)} clip(s): {left[:6]}")
    print("[voice] all clips in place")


if __name__ == "__main__":
    main()
