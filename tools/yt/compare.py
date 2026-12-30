"""Compares our topic with the leading public videos on YouTube (official Data API, reading only).
python tools/yt/compare.py <topic>      reads plan/compare/<topic>.words.json, writes plan/compare/<topic>.json
Kept: public facts of each video (title, length, views, likes, chapters) and numbers about its comments. Names and comment texts are not kept."""
import datetime as dt
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from yt_token import access_token

ROOT = Path(__file__).resolve().parents[2] / "plan/compare"
H = {"Authorization": "Bearer " + access_token()}
topic = sys.argv[1]
W = json.loads((ROOT / f"{topic}.words.json").read_text(encoding="utf-8"))


def api(what, **q):
    url = f"https://www.googleapis.com/youtube/v3/{what}?" + urllib.parse.urlencode(q)
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=40))


def seconds(t):
    d, h, m, s = (int(x or 0) for x in re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", t).groups())
    return d * 86400 + h * 3600 + m * 60 + s


found = {}
for q in W["search"]:
    for order in ("relevance", "viewCount"):
        k = dict(part="id", type="video", maxResults=25, q=q["q"], order=order, relevanceLanguage=q.get("lang", "en"), regionCode=q.get("region", "IN"))
        if q.get("since"):
            k["publishedAfter"] = q["since"] + "T00:00:00Z"
        for x in api("search", **k)["items"]:
            found.setdefault(x["id"]["videoId"], set()).add(q["group"])
ids, rows, now = list(found), [], dt.datetime.now(dt.timezone.utc)
for i in range(0, len(ids), 50):
    for v in api("videos", part="snippet,statistics,contentDetails", id=",".join(ids[i:i + 50]))["items"]:
        s, st, n = v["snippet"], v["statistics"], seconds(v["contentDetails"]["duration"])
        if n < 240 or not re.search(W["must"], s["title"] + " " + s["description"][:300], re.I):
            continue
        age = max(1, (now - dt.datetime.fromisoformat(s["publishedAt"].replace("Z", "+00:00"))).days)
        views = int(st.get("viewCount", 0))
        rows.append(dict(id=v["id"], title=s["title"], channel=s["channelTitle"], date=s["publishedAt"][:10], minutes=round(n / 60, 1), views=views, per_day=round(views / age, 1),
                         likes_per_1000=round(1000 * int(st.get("likeCount", 0)) / max(1, views), 1), comments=int(st.get("commentCount", 0)), lang=s.get("defaultAudioLanguage", ""), groups=sorted(found[v["id"]]),
                         chapters=re.findall(r"(?m)^\W{0,4}((?:\d{1,2}:)?\d{1,2}:\d{2}\W+.{2,80})$", s["description"]), code=bool(re.search(r"github\.com|source code|\bcode\b", s["description"], re.I))))
rows.sort(key=lambda r: -r["per_day"])
pick, seen = [], {}
for r in rows:                                                 # at most two videos of one channel
    if seen.get(r["channel"], 0) < 2 and len(pick) < W.get("top", 24):
        pick.append(r)
        seen[r["channel"]] = seen.get(r["channel"], 0) + 1
for r in pick:
    texts, page = [], ""
    try:
        for _ in range(3):
            c = api("commentThreads", part="snippet", videoId=r["id"], maxResults=100, order="relevance", textFormat="plainText", **({"pageToken": page} if page else {}))
            texts += [x["snippet"]["topLevelComment"]["snippet"]["textDisplay"] for x in c["items"]]
            page = c.get("nextPageToken", "")
            if not page:
                break
    except urllib.error.HTTPError as e:
        r["comments_closed"] = e.code
    r["read"] = len(texts)
    r["themes"] = {k: sum(bool(re.search(p, t, re.I)) for t in texts) for k, p in W["themes"].items()}
    if "--show" in sys.argv:                                   # for reading once in the log, without names
        for t in [t for t in texts if re.search(W["themes"]["stuck"] + "|" + W["themes"]["praise_teaching"], t, re.I)][:7]:
            print("SAID", r["id"], "|", re.sub(r"@\S+|https?://\S+|\S+@\S+|\+?\d[\d \-]{8,}", "…", t).replace("\n", " ")[:260])
(ROOT / f"{topic}.json").write_text(json.dumps(dict(date=now.date().isoformat(), found=len(ids), fitting=len(rows), videos=pick), ensure_ascii=False, indent=1), encoding="utf-8")
for r in pick:
    print("VIDEO", json.dumps({k: r[k] for k in ("id", "title", "channel", "date", "minutes", "views", "per_day", "likes_per_1000", "comments", "code", "read", "themes")} | {"chapters": len(r["chapters"])}, ensure_ascii=False))
print("found", len(ids), "fitting", len(rows))
