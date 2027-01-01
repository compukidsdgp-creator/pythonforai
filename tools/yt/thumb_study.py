"""What do the thumbnails of the most watched videos of our niche look like?  python tools/yt/thumb_study.py <folder>
For each channel: the newest 200 uploads, the long videos with the most views against the usual view count of that channel, and its weakest ones to compare. Pictures are only looked at, never published."""
import io
import json
import re
import statistics
import sys
import urllib.parse
import urllib.request
from pathlib import Path

from yt_token import access_token

CHANNELS = ["@CodeWithHarry", "@krishnaik06", "@ApnaCollegeOfficial", "@campusx-official", "@wscubetech", "@shradhaKD", "@Telusko", "@TechWithTim", "@NetworkChuck", "@Fireship", "@KevinStratvert", "@LeilaGharani", "@SatishDhawale", "@programmingwithmosh", "@NicholasRenotte", "@CodeBasics"]
TOK, API = access_token(), "https://www.googleapis.com/youtube/v3/"


def call(path, **p):
    return json.load(urllib.request.urlopen(urllib.request.Request(API + path + "?" + urllib.parse.urlencode(p), headers={"Authorization": "Bearer " + TOK}), timeout=30))


def seconds(d):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", d)
    return sum(int(x or 0) * k for x, k in zip(m.groups(), (86400, 3600, 60, 1))) if m else 0


if __name__ == "__main__":
    out, rows = Path(sys.argv[1]), []
    out.mkdir(parents=True, exist_ok=True)
    for h in CHANNELS:
        try:
            c = call("channels", part="contentDetails,snippet", forHandle=h)["items"][0]
        except (KeyError, IndexError, OSError):
            print("not found", h)
            continue
        ids, page = [], ""
        for _ in range(4):
            r = call("playlistItems", part="contentDetails", playlistId=c["contentDetails"]["relatedPlaylists"]["uploads"], maxResults=50, **({"pageToken": page} if page else {}))
            ids += [i["contentDetails"]["videoId"] for i in r["items"]]
            page = r.get("nextPageToken")
            if not page:
                break
        v = []
        for i in range(0, len(ids), 50):
            v += call("videos", part="snippet,statistics,contentDetails", id=",".join(ids[i:i + 50]))["items"]
        v = [x for x in v if seconds(x["contentDetails"].get("duration", "")) > 200 and "viewCount" in x["statistics"]]
        if len(v) < 12:
            continue
        mid = statistics.median(int(x["statistics"]["viewCount"]) for x in v)
        v.sort(key=lambda x: -int(x["statistics"]["viewCount"]))
        for kind, part in (("top", v[:8]), ("low", v[-4:])):
            for x in part:
                t = x["snippet"]["thumbnails"]
                (out / f"{x['id']}.jpg").write_bytes(urllib.request.urlopen(t.get("maxres", t.get("standard", t["high"]))["url"], timeout=30).read())
                rows.append(dict(channel=h, kind=kind, id=x["id"], title=x["snippet"]["title"], views=int(x["statistics"]["viewCount"]), times=round(int(x["statistics"]["viewCount"]) / max(1, mid), 1), date=x["snippet"]["publishedAt"][:10]))
        print(h, len(v), "long videos, usual views", int(mid))
    (out / "rows.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
