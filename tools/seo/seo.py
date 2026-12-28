"""YouTube SEO for the admin's SEO tab.

    score()    checks every built video before it goes out: 10 plain checks, each with what to fix
    live()     words people searched, and videos that are shown but not clicked or left early
    changes()  edits that wait for the owner: channel page, "Watch next" links, new titles (seo/changes.json)
    apply      python3 tools/seo/seo.py apply <kind> <key>   run only by the owner's button (channel-change.yml)
"""
import json, re, sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for p in ("tools/posting", "tools/admin", "tools/yt", "tools/site"): sys.path.insert(0, str(ROOT / p))
import texts
MIN_SHOWN, LOW_CLICK, MIN_VIEWS, LOW_WATCH = 500, 3.0, 50, 30.0       # below these numbers it is too early, or fine
SMALL = set("a an and are for from how in into is it my of on or our the this to using vs what when with you your hindi tutorial project projects ka ke ki se me mein kaise kare".split())


def rd(root, p, d): f = root / p; return json.loads(f.read_text(encoding="utf-8")) if f.exists() else d
def words(s): return set(re.findall(r"[a-z0-9]+|[\u0900-\u097f]+", s.lower()))
def core(s): return {w[:-1] if len(w) > 4 and w.endswith("s") else w for w in words(s) - SMALL if len(w) > 1}


def score(plan, root=ROOT):
    out = []
    for v in plan["longs"]:
        f = root / "studio/specs" / f"{v['id']}.json"
        if not f.exists(): continue
        s = json.loads(f.read_text(encoding="utf-8")); q = s["seo"]; key = core(q["keyword"]); slug, _ = texts.guide(v["id"], root)
        try: t, err = texts.long_youtube(v, s, *texts.timing(s, root), root=root), ""
        except texts.NotReady as e: t, err = {"description": "", "tags": q["tags"]}, str(e)
        except SystemExit: continue                       # still being made: no voice yet
        n = t["description"].count("\n", t["description"].find("Chapters\n")) if "Chapters\n" in t["description"] else 0
        thumb = any((root / p).exists() for p in (f"studio/assets/thumbs/{v['id']}_thumb.jpg", f"studio/assets/{v['id']}_thumb.jpg"))
        reels = rd(root, f"studio/reels/{v['id']}.json", {"reels": []})["reels"]
        c = [("Search words are in the title", key <= core(q["title"]), "Missing: " + ", ".join(sorted(key - core(q["title"])))),
             ("Title fits on a phone (70 letters)", len(q["title"]) <= 70, f"{len(q['title'])} letters"),
             ("Title says Hindi", "Hindi" in q["title"], "Add (Hindi)"),
             ("Search words are in the first lines", key <= core(q["lead"][0]), "Missing: " + ", ".join(sorted(key - core(q["lead"][0])))),
             ("Links to the free code and the written guide", bool(slug) and not err, err or "Write the guide"),
             ("Chapters", n >= 3, "At least three are needed"),
             ("Tags match the topic", 5 <= len(q["tags"]) and any(len(key & core(x)) >= 2 for x in q["tags"]), "Add a tag close to the search words"),
             ("Own thumbnail", thumb, "Make a thumbnail"), ("Hindi title and description", "hi" in q, "Write them"),
             ("Three reels lead to it", len(reels) == 3, "Cut the reels")]
        out.append({"id": v["id"], "title": q["title"], "hi": q.get("hi", {}).get("title", ""), "keyword": q["keyword"], "score": round(100 * sum(ok for _, ok, _ in c) / len(c)), "fix": [[a, why] for a, ok, why in c if not ok], "done": [a for a, ok, _ in c if ok]})
    return out


def pct(v): return None if v is None else round(v * 100 if 0 < v <= 1 else v, 1)


def judge(rows):
    """Which public videos need work, and why. Too few numbers = no judgement."""
    out = []
    for r in rows:
        why = []
        if (r.get("shown") or 0) >= MIN_SHOWN and r.get("click") is not None and r["click"] < LOW_CLICK: why.append(f"Shown {r['shown']:,} times, but only {r['click']}% clicked: the title or thumbnail needs work")
        if r["views"] >= MIN_VIEWS and r.get("watched") is not None and r["watched"] < LOW_WATCH: why.append(f"People watch only {r['watched']}% of it: the start needs work")
        out.append(dict(r, why=why))
    return out


def ideas(found, plan, topics):
    """Marks search words that no planned video or topic covers yet."""
    have = [core(v["title"]) for v in plan["longs"]] + [core(t["title"] + " " + t.get("learn", "")) for t in topics]
    for f in found:
        w = core(f["words"]); f["new"] = len(w) >= 2 and "ai" not in words(f["words"]) - w and not any(len(w & h) >= max(2, len(w) - 1) for h in have) and not {"pythonforai"} & w
    return found


def clicks(tok, call, raw=None, days=28):
    """{video: [times the thumbnail was shown, clicks]} from YouTube's daily reach reports. The first call only asks YouTube to start making them."""
    import csv, io, urllib.request
    api = "https://youtubereporting.googleapis.com/v1/"
    kind = next((t["id"] for t in call(api + "reportTypes", tok).get("reportTypes", []) if t["id"].startswith("channel_reach_basic")), None)
    if not kind: return None
    job = next((j for j in call(api + "jobs", tok).get("jobs", []) if j["reportTypeId"] == kind), None)
    if not job: call(api + "jobs", tok, data=json.dumps({"reportTypeId": kind, "name": "Python for AI admin"}).encode(), headers={"Content-Type": "application/json"}); return None
    raw = raw or (lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"Authorization": "Bearer " + tok}), timeout=60).read().decode())
    since = (date.today() - timedelta(days=days)).isoformat() + "T00:00:00Z"; newest = {}
    for x in call(f"{api}jobs/{job['id']}/reports", tok, startTimeAtOrAfter=since, pageSize=100).get("reports", []):
        if x["createTime"] > newest.get(x["startTime"], {"createTime": ""})["createTime"]: newest[x["startTime"]] = x       # YouTube sometimes corrects a day
    rows = [(r["video_id"], int(float(r.get("video_thumbnail_impressions") or 0)), float(r.get("video_thumbnail_impressions_ctr") or 0)) for x in newest.values() for r in csv.DictReader(io.StringIO(raw(x["downloadUrl"])))]
    out, scale = {}, 100 if any(c > 1 for _, _, c in rows) else 1          # the rate may come as 0.05 or as 5
    for v, n, c in rows: a = out.setdefault(v, [0, 0]); a[0] += n; a[1] += n * c / scale
    return out


def rate(shown, clicked): return round(100 * clicked / shown, 1) if shown else None


def live(yt, plan, topics, call, token=None):
    """Numbers from YouTube and Google. Each part may be missing without hiding the others."""
    from build_admin import ApiError, optional, today
    from yt_token import access_token
    tok, end, notes = access_token(), today(), []

    def report(metrics, days=28, **kw):
        r = call("https://youtubeanalytics.googleapis.com/v2/reports", tok, ids="channel==MINE", startDate=(end - timedelta(days=days)).isoformat(), endDate=end.isoformat(), metrics=metrics, **kw)
        n = [c["name"] for c in r["columnHeaders"]]; return [dict(zip(n, row)) for row in r.get("rows") or []]

    def part(name, fn):
        try: return fn()
        except ApiError as e:
            notes.append("Click numbers are off. Switch on “YouTube Reporting API” once in Google Cloud: https://console.cloud.google.com/apis/library/youtubereporting.googleapis.com" if name == "Click numbers" and "403" in str(e) else f"{name}: {e}"); return []
    found = [{"words": r["insightTrafficSourceDetail"], "where": "YouTube", "n": r["views"], "unit": "views"} for r in
             part("YouTube search words", lambda: report("views", dimensions="insightTrafficSourceDetail", filters="insightTrafficSourceType==YT_SEARCH", sort="-views", maxResults=25))]
    pub = {i["id"]: i for i in yt.get("items", []) if i["state"] == "public"}; rows = []
    base = {r["video"]: r for r in part("Watch numbers", lambda: report("views,averageViewPercentage", dimensions="video", sort="-views", maxResults=50))}
    seen = part("Click numbers", lambda: clicks(tok, call)) or {}
    for i, v in pub.items():
        b, s = base.get(i, {}), seen.get(i, [None, 0])
        rows.append({"id": i, "title": v["title"], "url": v["url"], "views": b.get("views", 0), "watched": pct(b.get("averageViewPercentage")), "shown": s[0], "click": rate(*s)})
    prop = rd(ROOT, "seo/index_status.json", {}).get("property")
    if prop:
        try:
            import indexing, urllib.parse
            g = json.loads(indexing.http("POST", f"{indexing.SC}/{urllib.parse.quote(prop, safe='')}/searchAnalytics/query", token or indexing.token(), {"startDate": (end - timedelta(days=28)).isoformat(), "endDate": end.isoformat(), "dimensions": ["query"], "rowLimit": 25}))
            found += [{"words": r["keys"][0], "where": "Google", "n": r["impressions"], "unit": "times shown", "clicks": r["clicks"], "place": round(r["position"], 1)} for r in g.get("rows", [])]
        except Exception as e: notes.append(f"Google search words: {type(e).__name__}")
    ch = optional(lambda: call("https://www.googleapis.com/youtube/v3/channels", tok, part="brandingSettings", mine="true")["items"][0]["brandingSettings"]["channel"], {})
    return {"status": "ok", "words": ideas(found, plan, topics), "videos": judge(rows), "notes": notes, "channel": {"description": ch.get("description", ""), "keywords": ch.get("keywords", "")}}


# ── Changes that wait for the owner ──────────────────────────────────────────
def keywords(l): return " ".join(f'"{k}"' if " " in k else k for k in l)


def follow(plan, ledger):
    """{video: the next one to watch}: the next public video of the same playlist, otherwise the next public video."""
    pub = {p["id"]: p for p in ledger["posts"] if p["kind"] == "long" and p["platform"] == "youtube" and p["status"] == "posted"}
    row = [v for v in plan["longs"] if v["id"] in pub]; out = {}
    for i, v in enumerate(row):
        rest = row[i + 1:]; same = [w for w in rest if w["playlist"].split()[0] == v["playlist"].split()[0]]
        if rest: w = (same or rest)[0]; out[v["id"]] = {"to": w["id"], "title": w["title"], "url": pub[w["id"]]["url"], "from": v["title"], "video": pub[v["id"]]["url"][-11:]}
    return out


def changes(plan, ledger, channel=None, root=ROOT):
    want, done, out = rd(root, "posting/channel.json", {}), rd(root, "seo/applied.json", {}), []
    if channel is not None and (channel["description"].strip() != want["description"].strip() or channel["keywords"].strip() != keywords(want["keywords"])):
        out.append({"kind": "channel", "key": "page", "what": "Channel page: description and search words", "old": channel["description"] or "(empty)", "new": want["description"] + "\n\nSearch words: " + ", ".join(want["keywords"])})
    links = {k: n for k, n in follow(plan, ledger).items() if done.get("next", {}).get(k) != n["to"]}
    if links: out.append({"kind": "next", "key": "all", "what": f"“Watch next” link in {len(links)} description(s)", "old": "", "new": "\n".join(f"{n['from']}  →  {n['title']}" for n in links.values())})
    for c in rd(root, "seo/changes.json", []):
        if c["id"] not in done.get("title", {}): out.append({"kind": "title", "key": c["id"], "what": "New title for a weak video", "old": c["old"], "new": c["new"], "why": c.get("why", "")})
    return out


def with_next(text, line):
    """Puts the line above the code link, and replaces an older one."""
    text = re.sub(r"(?m)^Watch next: .*\n+", "", text); i = text.find("Free code: ")
    return text[:i] + line + "\n\n" + text[i:] if i >= 0 else text.rstrip() + "\n\n" + line


def edit(yt, vid, **new):
    """Changes some of a video's texts and keeps the rest. YouTube deletes whatever is not sent back."""
    s = yt.get("videos", part="snippet", id=vid)["items"][0]["snippet"]; keep = {k: s[k] for k in ("title", "description", "tags", "categoryId", "defaultLanguage", "defaultAudioLanguage") if k in s}
    if callable(new.get("description")): new["description"] = new["description"](s["description"])
    yt.send("PUT", "videos", {"id": vid, "snippet": {**keep, **new}}, part="snippet")


def apply(kind, key, yt, plan, ledger, root=ROOT):
    done = rd(root, "seo/applied.json", {})
    if kind == "channel":
        want, c = rd(root, "posting/channel.json", {}), yt.get("channels", part="brandingSettings", mine="true")["items"][0]
        for x in (want["description"], *want["keywords"]): texts.check(x, 1000, "The channel text")
        b = {**c["brandingSettings"]["channel"], "description": want["description"], "keywords": keywords(want["keywords"]), "country": c["brandingSettings"]["channel"].get("country", "IN")}; b.pop("title", None)
        yt.send("PUT", "channels", {"id": c["id"], "brandingSettings": {"channel": b}}, part="brandingSettings"); said = "Channel page updated"
    elif kind == "next":
        n = 0
        for k, f in follow(plan, ledger).items():
            if done.get("next", {}).get(k) == f["to"]: continue
            edit(yt, f["video"], description=lambda d, f=f: texts.check(with_next(d, f"Watch next: {f['title']} {f['url']}"), 5000, "The description")); done.setdefault("next", {})[k] = f["to"]; n += 1
            (root / "seo/applied.json").write_text(json.dumps(done, indent=1, sort_keys=True) + "\n", encoding="utf-8")
        said = f"“Watch next” added to {n} video(s)"
    elif kind == "title":
        c = next((c for c in rd(root, "seo/changes.json", []) if c["id"] == key), None)
        if not c or key in done.get("title", {}): raise ValueError("this title change is not waiting")
        edit(yt, c["video"], title=texts.check(c["new"], 100, "The title")); done.setdefault("title", {})[key] = c["new"]; said = "New title is live: " + c["new"]
    else: raise ValueError("unknown change")
    (root / "seo/applied.json").write_text(json.dumps(done, indent=1, sort_keys=True) + "\n", encoding="utf-8"); return said


if __name__ == "__main__":
    import apis
    plan, ledger = (rd(ROOT, "posting/" + f, {}) for f in ("plan.json", "ledger.json"))
    if sys.argv[1:2] == ["score"]:
        for r in score(plan): print(r["score"], r["title"], *(f"\n    fix: {a} ({b})" for a, b in r["fix"]))
    elif sys.argv[1:2] == ["apply"]:
        try: said = apply(sys.argv[2], sys.argv[3], apis.YouTube(), plan, ledger)
        except (apis.ApiError, texts.NotReady, ValueError) as e: apis.telegram(f"Python for AI: the YouTube change was not made ({e})."); sys.exit(f"Not changed: {e}")
        print(said); apis.telegram("Python for AI: " + said + ".")
    else: sys.exit(__doc__)
