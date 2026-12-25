"""Evidence run: uploads one short PRIVATE test clip to the owner's channel,
reads it back, and builds the weekly channel report. Prints a JSON summary."""
import json, os, sys, urllib.parse, urllib.request
from datetime import date, timedelta
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from yt_token import access_token

tok = access_token()
H = {"Authorization": "Bearer " + tok}
clip = Path(__file__).parent / "test" / "brand_intro_test.mp4"
meta = {"snippet": {"title": "Test upload (private) - Python for AI Automation",
                    "description": "Private test upload made by the channel's own automation tool to verify the YouTube Data API integration.",
                    "categoryId": "27", "tags": ["test"]},
        "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False}}
data = clip.read_bytes()
init = urllib.request.Request(
    "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
    json.dumps(meta).encode(), headers={**H, "Content-Type": "application/json; charset=UTF-8",
                                        "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(len(data))})
loc = urllib.request.urlopen(init, timeout=60).headers["Location"]
put = urllib.request.Request(loc, data, method="PUT", headers={**H, "Content-Type": "video/mp4"})
vid = json.load(urllib.request.urlopen(put, timeout=300))
vid_id = vid["id"]
r = urllib.request.Request("https://www.googleapis.com/youtube/v3/videos?part=snippet,status,contentDetails&id=" + vid_id, headers=H)
back = json.load(urllib.request.urlopen(r, timeout=30))["items"][0]
end = date.today(); start = end - timedelta(days=28)
q = urllib.parse.urlencode({"ids": "channel==MINE", "startDate": start.isoformat(), "endDate": end.isoformat(),
                            "metrics": "views,estimatedMinutesWatched,subscribersGained,likes,comments"})
try:
    rep = json.load(urllib.request.urlopen(urllib.request.Request("https://youtubeanalytics.googleapis.com/v2/reports?" + q, headers=H), timeout=30))
    row = (rep.get("rows") or [[0, 0, 0, 0, 0]])[0]
    names = [h["name"] for h in rep["columnHeaders"]]
    report = dict(zip(names, row))
except urllib.error.HTTPError as e:
    report = {"error": e.code}
c = json.load(urllib.request.urlopen(urllib.request.Request("https://www.googleapis.com/youtube/v3/channels?part=snippet,statistics&mine=true", headers=H), timeout=30))["items"][0]
out = {"video_id": vid_id, "title": back["snippet"]["title"], "privacy": back["status"]["privacyStatus"],
       "upload_status": back["status"]["uploadStatus"], "duration": back["contentDetails"]["duration"],
       "published_at": back["snippet"]["publishedAt"], "channel": c["snippet"]["title"],
       "handle": c["snippet"].get("customUrl", ""), "channel_stats": c["statistics"],
       "report_28d": report, "report_window": f"{start} to {end}"}
print("SUMMARY " + json.dumps(out))
tg, chat = os.environ.get("TG"), os.environ.get("CHAT")
if tg:
    msg = (f"Python for AI: test upload done (private)\nVideo: {out['title']}\nStatus: {out['upload_status']}, {out['privacy']}\n"
           f"Studio: https://studio.youtube.com/video/{vid_id}/edit\n\nWeekly report ({out['report_window']}):\n"
           + "\n".join(f"  {k}: {v}" for k, v in report.items()) + "\n\nYou can delete the test video in Studio after the audit form is sent.")
    urllib.request.urlopen(f"https://api.telegram.org/bot{tg}/sendMessage",
                           urllib.parse.urlencode({"chat_id": chat, "text": msg, "disable_web_page_preview": "true"}).encode(), timeout=30)
