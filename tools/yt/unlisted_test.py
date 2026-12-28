"""Proof that this API project can publish: sets the private test video to unlisted, reads it back, and always sets it to private again.
Asked for by the owner on 29 Dec 2026, after Google ended the private-only rule (revision history, 2 Nov 2026)."""
import json, sys, time, urllib.error, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from yt_token import access_token

VID = json.loads((Path(__file__).resolve().parents[2] / "posting/plan.json").read_text(encoding="utf-8"))["test_videos"][0]
H = {"Authorization": "Bearer " + access_token(), "Content-Type": "application/json"}
API = "https://www.googleapis.com/youtube/v3/videos?part=status"


def call(url, body=None):
    with urllib.request.urlopen(urllib.request.Request(url, json.dumps(body).encode() if body else None, H, method="PUT" if body else "GET"), timeout=40) as r: return json.load(r)


def status(): return call(API + "&id=" + VID)["items"][0]["status"]


def put(privacy): return call(API, {"id": VID, "status": {"privacyStatus": privacy, "selfDeclaredMadeForKids": False}})


print("before:", status()["privacyStatus"])
try:
    put("unlisted"); time.sleep(20); s = status(); print("test:", s["privacyStatus"], "|", s["uploadStatus"], s.get("rejectionReason", ""))
except urllib.error.HTTPError as e: print("refused: HTTP", e.code)
finally:
    put("private"); time.sleep(5); print("after:", status()["privacyStatus"])
