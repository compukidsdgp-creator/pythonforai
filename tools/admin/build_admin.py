"""Builds the private admin data for the Python for AI channel.

Reads the repo (plan, ledger, specs, voice clips), GitHub, YouTube, Facebook, Instagram and
Pinterest, then seals everything into one encrypted file that only the admin password opens.
It only reads from the platforms; it never posts. Errors never print tokens.

    python3 tools/admin/build_admin.py --out DIR [--previous vault.json] [--plain FILE]
"""
import argparse, base64, hashlib, hmac, json, os, re, subprocess, sys
import urllib.error, urllib.parse, urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
IST = timezone(timedelta(hours=5, minutes=30))
REPO = os.environ.get("GITHUB_REPOSITORY", "compukidsdgp-creator/pythonforai")
GRAPH = "https://graph.facebook.com/"
PBKDF2_ROUNDS = 600_000
DAYS = 28
RANK = {"green": 0, "amber": 1, "red": 2}
LONG_PLATFORMS = ["youtube", "blog", "facebook", "pinterest"]
REEL_PLATFORMS = ["youtube", "instagram", "facebook", "pinterest"]
SECRETS = ["YT_CLIENT_ID", "YT_CLIENT_SECRET", "META_PAGE_TOKEN", "PINTEREST_APP_ID", "PINTEREST_APP_SECRET",
           "PINTEREST_REFRESH_TOKEN", "TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID", "HF_TOKEN", "LONGVID_VOICE_KEY",
           "DRIVE_CLIENT_ID", "DRIVE_CLIENT_SECRET", "DRIVE_REFRESH_TOKEN", "ADMIN_GH_TOKEN", "GSC_SERVICE_ACCOUNT_JSON"]


sys.modules.setdefault("build_admin", sys.modules[__name__])      # other tools must see the same ApiError when this file is run directly


class ApiError(Exception):
    pass


def day_name(iso):
    d = date.fromisoformat(iso); return f"{d.day} {d:%b}"


def today():
    return datetime.now(IST).date()


def call(url, token=None, data=None, headers=None, **params):
    """JSON request. Raises ApiError with a status code only: no URL, no token, no response text."""
    if params:
        url += "?" + urllib.parse.urlencode(params)
    h = dict(headers or {})
    if token:
        h["Authorization"] = "Bearer " + token
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data, h), timeout=40) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            err = json.loads(e.read()).get("error", {})
            code = err.get("code") if isinstance(err, dict) else None
        except ValueError:
            code = None
        raise ApiError(f"HTTP {e.code}" + (f", code {code}" if code else "")) from None
    except (urllib.error.URLError, TimeoutError):
        raise ApiError("no connection") from None


def optional(fn, default=None):
    """For extra numbers: a refused metric must not hide the rest of the platform."""
    try:
        return fn()
    except (ApiError, KeyError, IndexError, TypeError, ValueError):
        return default


# ── Encryption ───────────────────────────────────────────────────────────────
def password():
    """ADMIN_PASSWORD if set, otherwise a strong one derived from an existing secret."""
    p = os.environ.get("ADMIN_PASSWORD", "")
    if p:
        if len(p) < 14:
            sys.exit("ADMIN_PASSWORD is too short: use at least 14 characters.")
        return p
    seed = os.environ.get("YT_CLIENT_SECRET", "")
    if not seed:
        return None
    raw = base64.b32encode(hmac.new(seed.encode(), b"python-for-ai-admin-v1", hashlib.sha256).digest()).decode().lower()
    return "-".join(raw[i:i + 5] for i in range(0, 25, 5))


def _key(pw, salt, rounds):
    return hashlib.pbkdf2_hmac("sha256", pw.encode(), salt, rounds, 32)


def seal(data, pw):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    salt, iv = os.urandom(16), os.urandom(12)
    ct = AESGCM(_key(pw, salt, PBKDF2_ROUNDS)).encrypt(iv, json.dumps(data, ensure_ascii=False).encode(), None)
    b = lambda x: base64.b64encode(x).decode()
    return {"v": 1, "iter": PBKDF2_ROUNDS, "salt": b(salt), "iv": b(iv), "data": b(ct)}


def unseal(vault, pw):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    d = base64.b64decode
    return json.loads(AESGCM(_key(pw, d(vault["salt"]), vault["iter"])).decrypt(d(vault["iv"]), d(vault["data"]), None))


# ── Posting tracker ──────────────────────────────────────────────────────────
def slots(launch, days, n):
    """The first n posting dates on the given weekdays, from the launch date on."""
    names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    want, out, d = {names.index(x) for x in days}, [], date.fromisoformat(launch)
    while want and len(out) < n:
        if d.weekday() in want:
            out.append(d)
        d += timedelta(days=1)
    return out


RENEW_DAYS = 10
STEPS = ["Script", "Voices", "Scenes", "Thumbnail", "Reels plan", "Written guide", "Video file", "Your approval", "Posted"]


def steps(vid, v, ledger, guides, root=ROOT):
    """The build steps of one video, read from the files that exist. True = done."""
    st = root / "studio"
    return [(st / f"specs/{vid}.json").exists(), any((st / "voice" / vid).glob("*.opus")), (st / f"templates/{vid}.html").exists(),
            any((st / p).exists() for p in (f"assets/thumbs/{vid}_thumb.jpg", f"assets/{vid}_thumb.jpg")),
            (st / f"reels/{vid}.json").exists(), vid in guides, bool(v.get("finished")), bool(ledger["approved"].get(vid)),
            any(p["id"] == vid and p["kind"] == "long" and p["platform"] == "youtube" and p["status"] == "posted" for p in ledger["posts"])]


def development(v, done, publish, now):
    """Finished, In work, Behind, Today, This week or Planned; and the spare days between ready and publish."""
    if v.get("finished"):
        return "Finished"
    on = v.get("build_on") and date.fromisoformat(v["build_on"])
    if on and now > on:
        return "Behind"
    return "In work" if any(done) else "Today" if on == now else "This week" if on and (on - now).days <= 7 else "Planned"


def playlists(longs, root=ROOT):
    """Every playlist with all its topics, from plan/pipeline.json. Dates and stages come from the tracker, so they cannot disagree."""
    f, c = root / "plan/pipeline.json", root / "posting/channel.json"
    if not f.exists():
        return []
    names = json.loads(c.read_text(encoding="utf-8"))["playlists"] if c.exists() else {}
    by, out = {v["id"]: v for v in longs}, {}
    for t in json.loads(f.read_text(encoding="utf-8"))["topics"]:
        if t["status"] == "Merged":
            continue
        p = out.setdefault(t["pl"], {"no": t["pl"], "name": t["playlist"], "group": t["group"], "youtube": names.get(str(t["pl"]), {}).get("title", ""), "topics": []})
        v = by.get(t["id"]) if t["id"] else None
        p["topics"].append({"no": t["no"], "title": t["topic"], "what": t.get("what", ""), "note": t.get("note", ""), "demand": t.get("demand", ""), "id": v["id"] if v else ""})
    for v in sorted((v for v in longs if v.get("also")), key=lambda v: v["series"]):          # a part of a series that lives in another playlist too
        p = out.get(int(v["also"].split()[0]))
        if p: p["topics"].append({"no": "", "title": v["title"], "what": f"Also in playlist {v['playlist'].split()[0]}", "note": "", "demand": "", "id": v["id"]})
    for p in out.values():
        if any(by.get(x["id"], {}).get("series") for x in p["topics"]) and p["no"] == 37:
            p["topics"].sort(key=lambda x: by[x["id"]]["series"])
            for x in p["topics"]: x["no"] = f"37.{by[x['id']]['series']}"
    return [out[k] for k in sorted(out)]


def tracker(plan, ledger, root=ROOT):
    posts = {(p["id"], p["kind"], p.get("n", 0), p["platform"]): p for p in ledger["posts"]}
    dates = slots(plan["launch_date"], plan["long_days"], len(plan["longs"])) if plan.get("launch_date") else []

    def cells(vid, kind, n, platforms, due):
        out = {}
        for pf in platforms:
            p = posts.get((vid, kind, n, pf))
            out[pf] = {"status": p["status"], "date": p.get("date"), "url": p.get("url")} if p else \
                {"status": "waiting", "date": due(pf)}
        return out

    guides = {json.loads(f.read_text(encoding="utf-8")).get("video") for f in (root / "blog/posts").glob("*/post.json")}
    pipe = root / "plan/pipeline.json"
    info = {t["id"]: t for t in json.loads(pipe.read_text(encoding="utf-8"))["topics"] if t["id"]} if pipe.exists() else {}
    longs, reels, now = [], [], today()
    for i, v in enumerate(plan["longs"]):
        vid, day = v["id"], dates[i] if dates else None
        spec = (root / "studio/specs" / f"{vid}.json").exists()
        voice = any((root / "studio/voice" / vid).glob("*.opus"))
        scenes = (root / "studio/templates" / f"{vid}.html").exists()
        approved = ledger["approved"].get(vid)
        plus = lambda k: (day + timedelta(days=k)).isoformat() if day else None
        c = cells(vid, "long", 0, LONG_PLATFORMS,
                  lambda pf: plus(plan["facebook_full_video_offset_days"] if pf == "facebook" else 0))
        done = sum(x["status"] == "posted" for x in c.values())
        # an older version is not shown for approval while its new version is on the way. Ten days before its date it comes back, so that no date stays empty
        renew = bool(v.get("update")) and (v.get("finished") or "") < "2027-01-01" and not done and not (day and (day - now).days <= RENEW_DAYS)      # finished in 2027: the new version is here
        stage = ("Posted" if done == len(c) else "Posting" if done else "New version coming" if renew else "Approved" if approved else
                 "Your approval" if v.get("finished") else "Scenes" if scenes else "Voice" if voice else
                 "Script" if spec else "Planned")
        longs.append({"id": vid, "title": v["title"], "playlist": v["playlist"], "also": v.get("also", ""), "series": v.get("series"), "stage": stage,
                      "build_on": v.get("build_on"), "finished": v.get("finished"), "approved": approved, "cells": c})
        done_steps, t = steps(vid, v, ledger, guides, root), info.get(vid, {})
        longs[-1].update(order=i + 1, publish=day.isoformat() if day else None, steps=done_steps, dev=development(v, done_steps, day, now),
                         spare=(day - date.fromisoformat(v.get("finished") or v["build_on"])).days if day and (v.get("finished") or v.get("build_on")) else None,
                         reel_dates=[plus(k) for k in plan["reel_offsets_days"]], angle=v.get("angle", ""), care=v.get("must_include", ""),
                         demand=t.get("demand", ""), why=t.get("why", ""))
        built, ok = ledger["reels_built"].get(vid, []), vid in ledger.get("reels_approved", {})
        longs[-1]["reels"] = "" if renew else "approved" if built and ok else "built" if built else ""
        for n, name in enumerate(plan["reels_per_long"], 1):
            rc = cells(vid, "reel", n, REEL_PLATFORMS, lambda pf: plus(plan["reel_offsets_days"][n - 1]))
            rd = sum(x["status"] == "posted" for x in rc.values())
            reels.append({"id": vid, "n": n, "name": name, "title": v["title"], "cells": rc,
                          "stage": "Posted" if rd == len(rc) else "Posting" if rd else "New version coming" if renew else "Approved" if n in built and ok else "Your approval" if n in built else "Not cut yet"})
    titles = {v["id"]: v["title"] for v in plan["longs"]}
    recent = sorted((dict(p, title=titles.get(p["id"], p["id"])) for p in ledger["posts"] if p["status"] == "posted"),
                    key=lambda p: p.get("date") or "", reverse=True)[:40]
    return {"launch_date": plan.get("launch_date"), "longs": longs, "reels": reels, "recent": recent, "step_names": STEPS, "playlists": playlists(longs, root), "paused": bool(ledger.get("paused"))}


# ── Analytics ────────────────────────────────────────────────────────────────
def off(note):
    return {"status": "off", "note": note, "kpis": [], "daily": [], "items": []}


def youtube(tests):
    if not (os.environ.get("YT_CLIENT_ID") and os.environ.get("YT_CLIENT_SECRET")):
        return off("Not connected here.")
    sys.path.insert(0, str(ROOT / "tools/yt"))
    from yt_token import access_token
    tok, api = access_token(), "https://www.googleapis.com/youtube/v3/"
    ch = call(api + "channels", tok, part="snippet,statistics,contentDetails", mine="true")["items"][0]
    st, end = ch["statistics"], today()

    def report(days, metrics, **kw):
        r = call("https://youtubeanalytics.googleapis.com/v2/reports", tok, ids="channel==MINE",
                 startDate=(end - timedelta(days=days)).isoformat(), endDate=end.isoformat(), metrics=metrics, **kw)
        names = [c["name"] for c in r["columnHeaders"]]
        return [dict(zip(names, row)) for row in r.get("rows") or []]

    daily = optional(lambda: report(DAYS, "views,estimatedMinutesWatched,subscribersGained,subscribersLost",
                                    dimensions="day", sort="day"), [])
    by_type = lambda days: {r["creatorContentType"].lower().replace("_", ""): r for r in optional(
        lambda: report(days, "views,estimatedMinutesWatched", dimensions="creatorContentType"), [])}
    up = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    ids = [i["contentDetails"]["videoId"] for i in optional(
        lambda: call(api + "playlistItems", tok, part="contentDetails", playlistId=up, maxResults=50)["items"], [])]
    vids = call(api + "videos", tok, part="snippet,statistics,status", id=",".join(ids))["items"] if ids else []
    items = [{"id": v["id"], "title": v["snippet"]["title"], "url": "https://youtu.be/" + v["id"],
              "date": v["snippet"]["publishedAt"][:10], "state": "test" if v["id"] in tests else v["status"]["privacyStatus"],
              "views": int(v["statistics"].get("viewCount", 0)), "likes": int(v["statistics"].get("likeCount", 0)),
              "comments": int(v["statistics"].get("commentCount", 0))} for v in vids]
    tot = lambda k: sum(r.get(k, 0) for r in daily)
    regions = {}                                                   # views by country in the last 90 days, for the language decisions
    for g in ("all", "US", "CA", "BD"):
        for r in optional(lambda: report(90, "views", dimensions="video", sort="-views", maxResults=200, **({} if g == "all" else {"filters": f"country=={g}"})), []):
            regions.setdefault(r["video"], {})[g] = r["views"]
    return {"status": "ok", "note": ch["snippet"].get("customUrl", ""), "followers": int(st.get("subscriberCount", 0)),
            "kpis": [["Subscribers", int(st.get("subscriberCount", 0))], ["Views, 28 days", tot("views")],
                     ["Watch hours, 28 days", round(tot("estimatedMinutesWatched") / 60, 1)],
                     ["Net new subscribers", tot("subscribersGained") - tot("subscribersLost")]],
            "daily_label": "Views", "daily": [[r["day"], r["views"]] for r in daily], "items": items, "regions": regions,
            "goal": {"subs": int(st.get("subscriberCount", 0)),
                     "hours": round(by_type(365).get("videoondemand", {}).get("estimatedMinutesWatched", 0) / 60, 1),
                     "shorts": by_type(90).get("shorts", {}).get("views", 0)}}


def _series(resp):
    return [[v["end_time"][:10], v["value"]] for v in resp["data"][0]["values"]]


def meta():
    tok = os.environ.get("META_PAGE_TOKEN", "").strip()
    if not tok:
        n = "Waiting for the Meta setup (META_PAGE_TOKEN)."
        return off(n), off(n)
    pages = call(GRAPH + "me/accounts", tok, limit=100,
                 fields="id,name,access_token,instagram_business_account{id}")["data"]
    ids = json.loads((ROOT / "posting/meta.json").read_text(encoding="utf-8"))["page_ids"]
    page = next((p for p in pages if p["id"] in ids), None)      # matched by ID, so renaming the Page is safe
    if not page:
        n = "The token cannot see the Python for AI Page."
        return dict(off(n), status="error"), dict(off(n), status="error")
    pt, since, until = page["access_token"], (today() - timedelta(days=DAYS)).isoformat(), today().isoformat()

    def facebook():
        info = call(GRAPH + page["id"], pt, fields="followers_count")
        ins = lambda m: optional(lambda: _series(call(GRAPH + page["id"] + "/insights", pt, metric=m, period="day",
                                                      since=since, until=until)))
        views, eng = ins("page_media_view"), ins("page_post_engagements")
        items = []
        for p in optional(lambda: call(GRAPH + page["id"] + "/published_posts", pt, limit=12,
                                       fields="id,message,created_time,permalink_url")["data"], []):
            c = optional(lambda: call(GRAPH + p["id"], pt, fields="shares,reactions.summary(true).limit(0),comments.summary(true).limit(0)"), {})
            items.append({"title": (p.get("message") or "(no text)")[:90], "url": p.get("permalink_url"),
                          "date": p["created_time"][:10],
                          "views": optional(lambda: call(GRAPH + p["id"] + "/insights", pt, metric="post_media_view")["data"][0]["values"][0]["value"]),
                          "likes": optional(lambda: c["reactions"]["summary"]["total_count"]),
                          "comments": optional(lambda: c["comments"]["summary"]["total_count"])})
        return {"status": "ok" if views is not None else "limited",
                "note": "" if views is not None else "Views need the read_insights permission.",
                "followers": info.get("followers_count", 0),
                "kpis": [["Followers", info.get("followers_count", 0)],
                         ["Views, 28 days", sum(v for _, v in views) if views is not None else None],
                         ["Engagements, 28 days", sum(v for _, v in eng) if eng is not None else None]],
                "daily_label": "Views", "daily": views or [], "items": items}

    def instagram():
        ig = (page.get("instagram_business_account") or {}).get("id")
        if not ig:
            return off("No professional Instagram account is linked to the Page.")
        info = call(GRAPH + ig, pt, fields="username,followers_count,media_count")
        reach = optional(lambda: _series(call(GRAPH + ig + "/insights", pt, metric="reach", period="day", since=since, until=until)))
        total = lambda m: optional(lambda: call(GRAPH + ig + "/insights", pt, metric=m, period="day", metric_type="total_value",
                                                since=since, until=until)["data"][0]["total_value"]["value"])
        items = []
        for m in optional(lambda: call(GRAPH + ig + "/media", pt, limit=12, fields="id,caption,permalink,timestamp,like_count,comments_count")["data"], []):
            ins = optional(lambda: {d["name"]: d["values"][0]["value"] for d in
                                    call(GRAPH + m["id"] + "/insights", pt, metric="views,saved,shares")["data"]}, {})
            items.append({"title": (m.get("caption") or "(no caption)")[:90], "url": m.get("permalink"), "date": m["timestamp"][:10],
                          "views": ins.get("views"), "likes": m.get("like_count"), "comments": m.get("comments_count"),
                          "saves": ins.get("saved"), "shares": ins.get("shares")})
        return {"status": "ok" if reach is not None else "limited",
                "note": "@" + info["username"] if reach is not None else "Reach needs the instagram_manage_insights permission.",
                "followers": info.get("followers_count", 0),
                "kpis": [["Followers", info.get("followers_count", 0)], ["Views, 28 days", total("views")],
                         ["Interactions, 28 days", total("total_interactions")], ["Posts", info.get("media_count", 0)]],
                "daily_label": "Accounts reached", "daily": reach or [], "items": items}
    return guard(facebook), guard(instagram)


def pinterest():
    app, sec, ref = (os.environ.get(k, "") for k in ("PINTEREST_APP_ID", "PINTEREST_APP_SECRET", "PINTEREST_REFRESH_TOKEN"))
    if not (app and sec and ref):
        return off("Waiting for the Pinterest setup.")
    api = "https://api.pinterest.com/v5/"
    tok = call(api + "oauth/token", data=urllib.parse.urlencode({"grant_type": "refresh_token", "refresh_token": ref}).encode(),
               headers={"Authorization": "Basic " + base64.b64encode(f"{app}:{sec}".encode()).decode(),
                        "Content-Type": "application/x-www-form-urlencoded"})["access_token"]
    me = call(api + "user_account", tok)
    a = optional(lambda: call(api + "user_account/analytics", tok, start_date=(today() - timedelta(days=DAYS)).isoformat(),
                              end_date=today().isoformat(), metric_types="IMPRESSION,OUTBOUND_CLICK,SAVE")["all"], {})
    s = a.get("summary_metrics", {})
    return {"status": "ok" if a else "limited", "note": "@" + me.get("username", ""), "followers": me.get("follower_count", 0),
            "kpis": [["Followers", me.get("follower_count", 0)], ["Impressions, 28 days", s.get("IMPRESSION")],
                     ["Clicks to the blog", s.get("OUTBOUND_CLICK")], ["Saves", s.get("SAVE")]],
            "daily_label": "Impressions", "items": [],
            "daily": [[r["date"], r["metrics"].get("IMPRESSION", 0)] for r in a.get("daily_metrics", []) if r.get("metrics")]}


def guard(fn, *a):
    try:
        return fn(*a)
    except ApiError as e:
        return dict(off(f"Could not read it: {e}"), status="error")
    except Exception as e:
        print(f"[admin] {getattr(fn, '__name__', 'source')}: {type(e).__name__}", file=sys.stderr)
        return dict(off(f"Unexpected answer ({type(e).__name__})."), status="error")


# ── Repo health ──────────────────────────────────────────────────────────────
LEAKS = {"GitHub token": r"\b(?:ghp|gho|ghs)_[A-Za-z0-9]{36}\b|\bgithub_pat_[A-Za-z0-9_]{60,}",
         "Meta token": r"\bEAA[A-Za-z0-9]{80,}", "Google key": r"\bAIza[A-Za-z0-9_-]{35}\b|\bGOCSPX-[A-Za-z0-9_-]{20,}",
         "Telegram bot token": r"\b\d{8,10}:AA[A-Za-z0-9_-]{33}\b", "Hugging Face token": r"\bhf_[A-Za-z0-9]{30,}\b",
         "Claude key": r"\bsk-ant-[A-Za-z0-9_-]{40,}"}


def scan_files(root=ROOT):
    names = [f for f in subprocess.run(["git", "ls-files", "-z"], cwd=root, capture_output=True, check=True)
             .stdout.decode().split("\0") if f and (root / f).is_file()]
    folders, big, leaks, total = {}, [], [], 0
    for f in names:
        p, size = root / f, (root / f).stat().st_size
        total += size
        top = f.split("/")[0] if "/" in f else "(root)"
        folders[top] = folders.get(top, 0) + size
        if size > 20 * 2**20:
            big.append([f, round(size / 2**20, 1)])
        if Path(f).name in (".env", "secrets.toml"):
            leaks.append([f, "secrets file"])
        elif size < 2 * 2**20:
            text = p.read_bytes().decode("utf-8", "ignore")
            leaks += [[f, kind] for kind, rx in LEAKS.items() if re.search(rx, text)]
    mb = lambda x: round(x / 2**20, 2)
    return {"files": len(names), "mb": mb(total), "big": big, "leaks": leaks,
            "folders": sorted(([k, mb(v)] for k, v in folders.items()), key=lambda x: -x[1])[:8]}


def health():
    tok, base = os.environ.get("GITHUB_TOKEN"), f"https://api.github.com/repos/{REPO}"
    h = {"Accept": "application/vnd.github+json"}
    gh = lambda path="", **kw: call(base + path, tok, headers=h, **kw)
    files, info = scan_files(), gh()
    flows = gh("/actions/workflows", per_page=100)["workflows"]
    runs, last = gh("/actions/runs", per_page=100)["workflow_runs"], {}
    for r in runs:
        if r["status"] == "completed" and r["conclusion"] not in ("skipped", "cancelled"):
            last.setdefault(r["workflow_id"], r)
    rows = []
    for w in sorted(flows, key=lambda w: w["name"].lower()):
        r = last.get(w["id"])
        rows.append({"name": w["name"], "url": r["html_url"] if r else w["html_url"], "state": w["state"],
                     "result": r["conclusion"] if r else None, "at": r["created_at"] if r else None,
                     "level": "amber" if w["state"] != "active" else "red" if r and r["conclusion"] != "success" else "green"})
    week = (datetime.now(timezone.utc) - timedelta(days=7)).strftime("%Y-%m-%dT%H:%M:%SZ")
    recent = [r for r in runs if r["created_at"] >= week and r["conclusion"] in ("success", "failure")]
    commits = gh("/commits", per_page=8)
    idle = (datetime.now(timezone.utc) - datetime.fromisoformat(commits[0]["commit"]["committer"]["date"].replace("Z", "+00:00"))).days
    size = round(info["size"] / 1024, 1)
    checks = [
        ["Leaked keys", "none found" if not files["leaks"] else f"{len(files['leaks'])} file(s) to clean now", "red" if files["leaks"] else "green"],
        ["Repo size", f"{size} MB of the 1,024 MB GitHub recommends", "red" if size > 1024 else "amber" if size > 700 else "green"],
        ["Large files", f"{len(files['big'])} over 20 MB", "amber" if files["big"] else "green"],
        ["Daily schedules", f"last commit {idle} day(s) ago; GitHub pauses schedules after 60 quiet days", "red" if idle > 55 else "amber" if idle > 40 else "green"],
        ["Open issues", str(info["open_issues_count"]), "green"]]
    return {"status": "ok", "checks": checks, "workflows": rows, "files": files,
            "week": [sum(r["conclusion"] == "success" for r in recent), len(recent)],
            "commits": [[c["commit"]["message"].splitlines()[0][:90], c["commit"]["committer"]["date"], c["html_url"]] for c in commits],
            "secrets": [[s, bool(os.environ.get(s))] for s in SECRETS] if os.environ.get("GITHUB_ACTIONS") else []}


def website():
    req = urllib.request.Request("https://pythonforai.in/", headers={"User-Agent": "Mozilla/5.0 (site check)"})
    try:
        return ["Website pythonforai.in", f"answers ({urllib.request.urlopen(req, timeout=25).status})", "green"]
    except urllib.error.HTTPError as e:
        up = e.code < 500
        return ["Website pythonforai.in", f"answers ({e.code})" if up else f"error {e.code}", "green" if up else "red"]
    except OSError:
        return ["Website pythonforai.in", "could not be reached from GitHub", "amber"]


# ── Promote, indexing and ads ────────────────────────────────────────────────
def growth(root=ROOT):
    rd = lambda p, d: json.loads((root / p).read_text(encoding="utf-8")) if (root / p).exists() else d
    web = root / "website"
    guides = [{"id": f.parent.name, **{k: g[k] for k in ("name", "title", "card")}, "url": f"https://pythonforai.in/blog/{f.parent.name}.html",
               "live": (web / f"blog/{f.parent.name}.html").exists()} for f in sorted((root / "blog/posts").glob("*/post.json"))
              for g in [json.loads(f.read_text(encoding="utf-8"))]]
    urls = re.findall(r"<loc>([^<]+)</loc>", (web / "sitemap.xml").read_text(encoding="utf-8"))
    st = rd("seo/index_status.json", {"google": "off", "note": "Waiting for the first run.", "pages": {}})
    ads = json.loads(re.search(r"/\*ADS\*/(.*?)/\*/ADS\*/", (web / "assets/js/ads.js").read_text(encoding="utf-8"), re.S).group(1))
    return {"promote": {"guides": guides, "people": rd("promote/recipients.json", []), "emails": rd("promote/emails.json", []),
                        "places": rd("promote/places.json", []), "status": rd("promote/status.json", {})},
            "indexing": {"urls": urls, "google": st["google"], "note": st.get("note", ""), "property": st.get("property"), "checked": st.get("checked"),
                         "pages": st.get("pages", {}), "asked": rd("seo/requests.json", {}), "pinged": rd("seo/indexnow.json", {})},
            "ads": ads}


# ── SEO and comments ─────────────────────────────────────────────────────────
def _tool(folder, name):
    sys.path.insert(0, str(ROOT / "tools" / folder))
    return __import__(name)


def seo(yt, plan, ledger, topics):
    s = _tool("seo", "seo")
    out = {"status": "ok", "score": s.score(plan), "words": [], "videos": [], "notes": [], "min": s.MIN_SHOWN}
    got = guard(s.live, yt, plan, topics, call) if yt["status"] == "ok" else off("YouTube is not connected here.")
    out.update({k: v for k, v in got.items() if k in ("words", "videos", "notes")})
    if got["status"] != "ok":
        out["notes"] = [got["note"]]
    out["changes"] = s.changes(plan, ledger, got.get("channel"))
    return out


def comments(plan, ledger, prev):
    """Open comments with reply drafts. Nothing is sent from here."""
    c = _tool("comments", "comments")
    from yt_token import access_token
    tok = access_token()
    get = lambda path, **p: call("https://www.googleapis.com/youtube/v3/" + path, tok, **p)
    state = c.rd(ROOT, c.STATE, {})
    items = c.collect(get, get("channels", part="id", mine="true")["items"][0]["id"], c.videos(plan, ledger), state, prev)
    if os.environ.get("GITHUB_ACTIONS"):
        c.draft(items)
    return {"status": "ok", "note": "", "items": items, "first": c.firsts(plan, ledger, state), "answered": sum(v["s"] == "replied" for v in state.get("done", {}).values())}


# ── Languages: where each video gets an own English or Bengali voice ──────────
def languages(yt, ledger, links, root=ROOT):
    s = _tool("seo", "languages")
    live = {p["id"]: yt.get("regions", {}).get(p["url"].rstrip("/").split("/")[-1], {}) for p in ledger["posts"] if p["kind"] == "long" and p["platform"] == "youtube" and p.get("url")}
    P, D = s.rd(root / "plan/languages.json"), s.rd(root / "plan/language_demand.json", {})
    out = {"status": "ok", "videos": s.plan(root, links, live), "left": len(s.due(P, D, today())), "min": s.LIVE_VIEWS, "topics": []}
    for r in out["videos"].values():
        for g in s.LANGS: r[g]["link"] = links.get(r[g]["file"])
    for k, t in P["topics"].items():
        d = D.get(k, {}); row = {"name": t["name"], "trend": {g: v for g, v in (d.get("trend") or {}).items() if g != "day"}, "n": sum(v["topic"] == k for v in P["videos"].values())}
        for g in s.LANGS: res, why = s.verdict(g, d); row[g] = {"result": res, "why": why, "views": (d.get(g) or {}).get("views"), "words": t[g]}
        out["topics"].append(row)
    return out


# ── Put together ─────────────────────────────────────────────────────────────
def drive_links():
    """{video id: private Drive link}; language voices keep their full name (.mp3). An empty answer only hides the View buttons."""
    sys.path.insert(0, str(ROOT / "tools/drive"))
    import drive
    if not drive.configured():
        return {}, "Drive keys are not set, so there are no View video links."
    try:
        return {n[:-4] if n.endswith(".mp4") else n: u for n, u in drive.listing(drive.token()).items() if n.endswith((".mp4", ".mp3"))}, None
    except drive.DriveError as e:
        return {}, f"View video links are missing: {e}"


def attention(d, plan):
    out = []
    add = lambda level, text, tab: out.append({"level": level, "text": text, "tab": tab})
    for name, a in d["analytics"].items():
        if a["status"] == "error":
            add("red", f"{name.title()}: {a['note']}", "analytics")
        elif a["status"] == "limited":
            add("amber", f"{name.title()}: {a['note']}", "analytics")
    h = d["health"]
    if h["status"] != "ok":
        add("red", "Repo health: " + h["note"], "health")
    for n, t, lv in h.get("checks", []):
        if lv != "green":
            add(lv, f"{n}: {t}", "health")
    for w in h.get("workflows", []):
        if w["level"] != "green":
            add(w["level"], f"Workflow “{w['name']}”: " + (w["result"] if w["state"] == "active" else "switched off"), "health")
    L = d.get("lessons") or {}
    if L.get("waiting") and (len(L["waiting"]) >= 12 or L["waiting"][0]["date"] <= (today() + timedelta(days=10)).isoformat()):
        add("you", f"{len(L['waiting'])} website lessons are ready to look at and approve", "lessons")
    if any(x["date"] <= (today() + timedelta(days=7)).isoformat() and not x["written"] for x in L.get("soon", [])):
        add("amber", "A website lesson due this week is not written yet", "lessons")
    for v in d["tracker"]["longs"]:
        if v["stage"] == "Your approval":
            add("you", f"“{v['title']}” is finished and waits for your approval", "tracker")
            out[-1]["video"] = v["id"]
        elif v["reels"] == "built":
            add("you", f"The reels of “{v['title']}” are ready to watch and approve", "tracker")
            out[-1]["video"] = v["id"]
        elif v["dev"] == "Behind" and today() > date.fromisoformat(v["build_on"]) + timedelta(days=1):
            add("amber", f"“{v['title']}” was due to be built on {v['build_on']}", "tracker")
    for r in d["tracker"]["longs"] + d["tracker"]["reels"]:
        for pf, c in r["cells"].items():
            if c["status"] == "failed":
                add("red", f"“{r['title']}” was not posted on {pf.title()}", "tracker")
    if d["tracker"]["paused"]:
        add("you", "Posting is paused. Nothing goes out until you resume it", "tracker")
    if d.get("drive_note"):
        add("amber", d["drive_note"], "tracker")
    for c in d["seo"]["changes"]:
        add("you", f"{c['what']} waits for your approval", "seo")
    for v in d["seo"]["videos"]:
        if v["why"]:
            add("amber", f"“{v['title']}”: {v['why'][0]}", "seo")
    for v in d["seo"]["score"]:
        if v["score"] < 80:
            add("amber", f"SEO score of “{v['title']}” is {v['score']}", "seo")
    G = d.get("languages") or {"status": "off"}
    if G["status"] == "error":
        add("amber", f"Languages: {G['note']}", "languages")
    by = {v["id"]: v for v in d["tracker"]["longs"]}
    for vid, r in G.get("videos", {}).items():
        for g, name in (("en", "English"), ("bn", "Bengali")):
            v, x = by[vid], r[g]
            if x["stage"] == "Ready for you":
                add("you", f"Add the {name} voice to “{v['title']}” in YouTube Studio", "languages")
            elif x["want"] and not x["steps"][2] and v["publish"] and v["publish"] <= (today() + timedelta(days=4)).isoformat() and v["cells"]["youtube"]["status"] != "posted":
                add("wait", f"The {name} voice of “{v['title']}” is not ready yet, {day_name(v['publish'])}. The Hindi video goes out on time", "languages")
    c = d["comments"]
    if c["status"] == "error":
        add("amber", f"Comments: {c['note']}", "comments")
    n = sum(not x["spam"] for x in c["items"])
    if n:
        add("you", f"{n} comment(s) wait for your reply", "comments")
    for f in c.get("first", []):
        add("you", f"{'Pin' if f['posted'] else 'Post'} the first comment of “{f['title']}”", "comments")
    if not plan.get("launch_date"):
        add("you", "Launch date is not decided, so posting dates are empty", "tracker")
    for w in plan.get("waiting_on", []):
        days = (today() - date.fromisoformat(w["since"])).days
        add("wait", f"{w['what']}: waiting for {w['who']}, {days} day(s). {w['note']}", "overview")
    for n in ("facebook", "instagram", "pinterest"):
        if d["analytics"][n]["status"] == "off":
            add("wait", f"{n.title()}: {d['analytics'][n]['note']}", "analytics")
    order = {"red": 0, "you": 1, "amber": 2, "wait": 3}
    return sorted(out, key=lambda x: order[x["level"]])


def build(previous=None):
    plan = json.loads((ROOT / "posting/plan.json").read_text(encoding="utf-8"))
    ledger = json.loads((ROOT / "posting/ledger.json").read_text(encoding="utf-8"))
    yt = guard(youtube, plan["test_videos"])
    m = guard(meta)
    fb, ig = m if isinstance(m, tuple) else (m, dict(m))
    d = {"built": datetime.now(IST).isoformat(timespec="minutes"), "repo": REPO, "tracker": tracker(plan, ledger),
         "analytics": {"youtube": yt, "instagram": ig, "facebook": fb, "pinterest": guard(pinterest)},
         "health": guard(health),
         "topics": json.loads((ROOT / "plan/project_pool_additions.json").read_text(encoding="utf-8"))["new_topics"]}
    d.update(growth())
    d["seo"] = seo(yt, plan, ledger, d["topics"])
    d["lessons"] = _tool("../learn", "release").admin()
    d["comments"] = guard(comments, plan, ledger, ((previous or {}).get("comments") or {}).get("items", []))
    links, d["drive_note"] = drive_links()
    for v in d["tracker"]["longs"]:
        v["video"] = links.get(v["id"])
    d["languages"] = guard(languages, yt, ledger, links)
    for r in d["tracker"]["reels"]:
        r["video"] = links.get(f"{r['id']}_reel{r['n']}")
    d["approve_key"] = os.environ.get("ADMIN_GH_TOKEN", "").strip() or None      # only inside the encrypted data
    if d["health"]["status"] == "ok":
        d["health"]["checks"].append(website())
    hist = (previous or {}).get("history", {})
    now = {k: a["followers"] for k, a in d["analytics"].items() if a.get("followers") is not None}
    if now:
        hist[today().isoformat()] = now
    d["history"] = dict(sorted(hist.items())[-400:])
    d["attention"] = attention(d, plan)
    return d


def telegram(text):
    tg, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("TELEGRAM_CHAT_ID")
    if not (tg and chat):
        return False
    try:
        call(f"https://api.telegram.org/bot{tg}/sendMessage", data=urllib.parse.urlencode(
            {"chat_id": chat, "text": text, "disable_web_page_preview": "true"}).encode())
        return True
    except ApiError:
        return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--previous")
    ap.add_argument("--plain")
    ap.add_argument("--send-password", action="store_true")
    a = ap.parse_args()
    pw, out = password(), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    prev = None
    if a.previous and Path(a.previous).exists() and pw:
        try:
            prev = unseal(json.loads(Path(a.previous).read_text()), pw)
        except Exception:
            # Password changed: keep the old file beside the new one instead of losing the history.
            (out / "vault-old.json").write_bytes(Path(a.previous).read_bytes())
            print("Previous data uses another password; saved as vault-old.json.")
    d = build(prev)
    if a.plain:
        Path(a.plain).write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    if pw:
        (out / "vault.json").write_text(json.dumps(seal(d, pw)))
    elif not a.plain:
        sys.exit("No password available: set ADMIN_PASSWORD or YT_CLIENT_SECRET.")
    old = {x["text"] for x in (prev or {}).get("attention", []) if x["level"] == "red"}
    new = [x["text"] for x in d["attention"] if x["level"] == "red" and x["text"] not in old]
    if new:
        telegram("Python for AI admin: needs attention\n" + "\n".join("✗ " + t for t in new))
    known = {c["id"] for c in ((prev or {}).get("comments") or {}).get("items", [])}
    fresh = [c for c in d["comments"]["items"] if c["id"] not in known and not c.get("spam")]
    if fresh:
        telegram(f"Python for AI: {len(fresh)} new YouTube comment(s). Drafts are ready to check and send: https://%s.github.io/%s/admin/#comments" % tuple(REPO.split("/")))
    if a.send_password and pw:
        ok = telegram("Python for AI admin\nhttps://%s.github.io/%s/admin/\nPassword: %s\n\nKeep this message private." % (*REPO.split("/"), pw))
        print("Password sent to Telegram." if ok else "Password could not be sent.")
    print("Drive:", d["drive_note"] or f"{sum(bool(v['video']) for v in d['tracker']['longs'])} video link(s)", "| approve key:", "set" if d["approve_key"] else "not set")
    print("Built:", {k: v["status"] for k, v in d["analytics"].items()}, "health:", d["health"]["status"])
    print("SEO:", {k: len(d["seo"][k]) for k in ("score", "words", "videos", "changes")}, d["seo"]["notes"], "| comments:", d["comments"]["status"], len(d["comments"]["items"]))


if __name__ == "__main__":
    main()
