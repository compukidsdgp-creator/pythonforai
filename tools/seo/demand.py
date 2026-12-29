"""Measures YouTube demand for topics: what the videos found for a search earned in the last 12 months. Read only.
    python3 tools/seo/demand.py plan/demand_words.txt out.json      (one search costs 100 of the 10,000 daily units)"""
import json, os, re, statistics as st, sys, time, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "posting"))
from apis import ApiError, YouTube


REGION, LANG = os.environ.get("REGION") or "IN", os.environ.get("LANGUAGE") or "hi"


def seconds(s):
    d, h, m, x = (int(v or 0) for v in re.fullmatch(r"P(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?", s).groups()); return d * 86400 + h * 3600 + m * 60 + x


def suggestions(q):
    try:
        u = "https://suggestqueries.google.com/complete/search?" + urllib.parse.urlencode(dict(client="firefox", ds="yt", hl="en", gl=REGION.lower(), q=q))
        return json.loads(urllib.request.urlopen(u, timeout=15).read().decode("utf-8", "replace"))[1][:10]
    except Exception: return None


def measure(yt, q, now):
    r = yt.get("search", part="id", q=q, type="video", maxResults=30, regionCode=REGION, relevanceLanguage=LANG, publishedAfter=(now - timedelta(days=365)).strftime("%Y-%m-%dT%H:%M:%SZ"))
    ids = [i["id"]["videoId"] for i in r.get("items", []) if "videoId" in i["id"]]
    V = yt.get("videos", part="snippet,statistics,contentDetails", id=",".join(ids)).get("items", []) if ids else []
    ch = sorted({v["snippet"]["channelId"] for v in V}); subs = {c["id"]: int(c["statistics"].get("subscriberCount", 0)) for c in (yt.get("channels", part="statistics", id=",".join(ch)).get("items", []) if ch else [])}
    rows = []
    for v in V:
        age = max(1, (now - datetime.fromisoformat(v["snippet"]["publishedAt"].replace("Z", "+00:00"))).days)
        rows.append(dict(t=v["snippet"]["title"][:90], v=int(v["statistics"].get("viewCount", 0)), s=seconds(v["contentDetails"].get("duration", "PT0S")), subs=subs.get(v["snippet"]["channelId"], 0), age=age, lang=(v["snippet"].get("defaultAudioLanguage") or "")[:2]))
    long, short = [x for x in rows if x["s"] > 180], [x for x in rows if x["s"] <= 180]
    bangla = [x for x in long if x["lang"] == "bn" or re.search(r"[\u0980-\u09ff]|bangla|bengali", x["t"], re.I)]      # a search for "rag bangla" also finds Hindi and English videos
    med = lambda L: int(st.median([x["v"] for x in L])) if L else 0
    return dict(found=len(rows), long_median=med(long), long_top=max([x["v"] for x in long], default=0), short_median=med(short), short_top=max([x["v"] for x in short], default=0),
                per_day=round(st.median([x["v"] / x["age"] for x in long]), 1) if long else 0, small_wins=sum(1 for x in long if x["subs"] < 50000 and x["v"] > max(5000, 2 * x["subs"])), small_long=sum(1 for x in long if x["subs"] < 50000),
                bangla=len(bangla), bangla_median=med(bangla), bangla_top=max([x["v"] for x in bangla], default=0),
                hindi=sum(1 for x in rows if x["lang"] == "hi" or re.search(r"[\u0900-\u097f]|hindi", x["t"], re.I)), top=sorted(long, key=lambda x: -x["v"])[:4])


if __name__ == "__main__":
    yt, now, out = YouTube(), datetime.now(timezone.utc), {}
    for line in Path(sys.argv[1]).read_text(encoding="utf-8").split("\n"):
        if "|" not in line: continue
        k, q = line.split("|"); d = dict(q=q, suggest=suggestions(q))
        try: d.update(measure(yt, q, now))
        except ApiError as e:
            d["error"] = str(e); out[k] = d
            if e.code in (403, 429): print("stopped:", e, "after", len(out)); break
        out[k] = d; print("ROW", json.dumps({"k": k, **d}, ensure_ascii=False)); time.sleep(.2)
    Path(sys.argv[2]).write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8"); print(len(out), "topics measured")
