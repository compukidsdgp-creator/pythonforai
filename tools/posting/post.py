"""Posts approved videos and reels on their planned dates. Runs every hour in GitHub Actions (post.yml).

    post.py run                 post what is due
    post.py plan [--days N]     show what comes next and check every text; changes nothing
    post.py rehearse <id>       send reel 1 to Instagram and Facebook as an unpublished upload; nothing goes public

Rules it cannot skip: the long video and its reels each need the owner's approval; nothing before the launch date;
nothing at all unless the owner has switched posting on ("switched_on" in plan.json; on since 29 Dec 2026); never the same post twice
(each post is written down as "sending" and saved before it is sent)."""
import json, os, subprocess, sys, tempfile, time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for p in ("tools/posting", "tools/admin", "studio"): sys.path.insert(0, str(ROOT / p))
import texts
from apis import ApiError
from build_admin import slots

IST = timezone(timedelta(hours=5, minutes=30))
LEAD = {"long": 30, "reel": 20}          # hours before going public that YouTube gets the file (private until then)
LAST_TRY = 3
NAMES = {"youtube": "YouTube", "instagram": "Instagram", "facebook": "Facebook"}


def load(root=ROOT): return tuple(json.loads((root / "posting" / f).read_text(encoding="utf-8")) for f in ("plan.json", "ledger.json"))


def items(plan):
    """Every planned post, in order: {id, kind, n, platform, at, item}"""
    t, out = plan["posting"]["times"], []
    for v, day in zip(plan["longs"], slots(plan["launch_date"], plan["long_days"], len(plan["longs"]))):
        def add(kind, n, pf, d): out.append({"id": v["id"], "kind": kind, "n": n, "platform": pf, "item": v, "at": datetime.combine(day + timedelta(days=d), datetime.strptime(t[kind], "%H:%M").time(), IST)})
        add("long", 0, "youtube", 0); add("long", 0, "facebook", plan["facebook_full_video_offset_days"])
        for n, d in enumerate(plan["reel_offsets_days"], 1):
            for pf in ("youtube", "instagram", "facebook"): add("reel", n, pf, d)
    return sorted(out, key=lambda x: (x["at"], x["kind"], x["n"], x["platform"] != "youtube"))


def key(x): return x["id"], x["kind"], x.get("n", 0), x["platform"]


def allowed(x, plan, ledger):
    """Why this post may not go out, or None."""
    if ledger.get("paused"): return "posting is paused"
    if not plan["posting"]["switched_on"]: return "posting is not switched on"
    if x["at"].date() < date.fromisoformat(plan["launch_date"]): return "before the launch date"
    if x["id"] not in ledger["approved"]: return "the video is not approved"
    if x["kind"] == "reel" and x["id"] not in ledger.get("reels_approved", {}): return "the reels are not approved"
    if x["kind"] == "reel" and x["n"] not in ledger["reels_built"].get(x["id"], []): return "the reel is not cut yet"
    return None


def due(plan, ledger, now):
    """Posts to send now. At most one long and one reel per platform per day, oldest first, so a delay never causes a burst."""
    posts = {key(p): p for p in ledger["posts"]}; out, used = [], set()
    for p in ledger["posts"]:
        if p["status"] in ("posted", "scheduled", "sending"): used.add((p["kind"], p["platform"], p["date"]))
    for x in items(plan):
        p = posts.get(key(x))
        if p and (p["status"] != "sending" and p["status"] != "retry"): continue
        lead = LEAD[x["kind"]] if x["platform"] == "youtube" else 0
        if x["at"] - timedelta(hours=lead) > now or allowed(x, plan, ledger): continue
        y = posts.get((x["id"], "long", 0, "youtube"))
        if (x["kind"], x["platform"]) != ("long", "youtube") and not (y and y["status"] == "posted"): continue     # its link must work first
        x["go"] = max(x["at"], now + timedelta(minutes=30)) if x["platform"] == "youtube" else now
        slot = (x["kind"], x["platform"], x["go"].date().isoformat())
        if not p and slot in used: continue
        used.add(slot); out.append(dict(x, before=p))
    return out


def entry(x, status, **kw):
    return {"id": x["id"], "kind": x["kind"], **({"n": x["n"]} if x["kind"] == "reel" else {}), "platform": x["platform"], "status": status, "date": x["go"].date().isoformat(), **kw}


def place(item, plan, ledger):
    """Position in the freelancer series: after the earlier parts that are already public."""
    out = {p["id"] for p in ledger["posts"] if p["kind"] == "long" and p["platform"] == "youtube" and p["status"] == "posted"}
    return sum(v["id"] in out and v.get("series", 99) < item["series"] for v in plan["longs"])


class Store:
    """The ledger in the repository. Each change is made on the newest copy and pushed before anything else happens."""
    def __init__(self, root=ROOT): self.root = root

    def git(self, *a): return subprocess.run(["git", *a], cwd=self.root, capture_output=True, text=True)

    def change(self, fn, msg):
        f = self.root / "posting/ledger.json"
        for t in range(8):
            if self.git("fetch", "-q", "origin", "main").returncode or self.git("reset", "-q", "--hard", "origin/main").returncode: time.sleep(3); continue
            led = json.loads(f.read_text(encoding="utf-8")); fn(led)
            f.write_text(json.dumps(led, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"); self.git("add", "posting/ledger.json")
            if not self.git("diff", "--cached", "--quiet").returncode: return led
            self.git("commit", "-q", "-m", msg)
            if not self.git("push", "-q", "origin", "HEAD:main").returncode: return led
            time.sleep(2 + t)
        raise ApiError("the posting list could not be saved, so nothing was sent")

    def read(self): return self.change(lambda led: None, "")

    def put(self, e):
        def fn(led): led["posts"] = [p for p in led["posts"] if key(p) != key(e)] + [e]
        return self.change(fn, f"Posting: {e['id']} {e['kind']} {e.get('n', '')} {e['platform']} {e['status']}".replace("  ", " "))


class Poster:
    def __init__(self, store, now, yt, meta, files, say):
        self.store, self.now, self._yt, self._meta, self.files, self.say = store, now, yt, meta, files, say
        self.changed, self.live = False, []; self.made = {}

    def once(self, k, make):
        if k not in self.made: self.made[k] = make()
        return self.made[k]

    def yt(self): return self.once("yt", self._yt)

    def meta(self): return self.once("meta", self._meta)

    def words(self, x, ledger):
        spec = json.loads((ROOT / "studio/specs" / f"{x['id']}.json").read_text(encoding="utf-8")); it = x["item"]
        y = next((p for p in ledger["posts"] if key(p) == (x["id"], "long", 0, "youtube")), {}).get("url", "")
        if x["kind"] == "reel":
            r = next(r for r in json.loads((ROOT / "studio/reels" / f"{x['id']}.json").read_text(encoding="utf-8"))["reels"] if r["n"] == x["n"])
            return texts.reel(it, spec, r, x["platform"], y)
        return texts.long_youtube(it, spec, *texts.timing(spec)) if x["platform"] == "youtube" else texts.long_facebook(it, spec, y)

    def find(self, x, t):
        """A post that already went out in a run that stopped half-way."""
        if x["platform"] == "youtube":
            v = next((v for v in self.yt().recent() if v["title"] == t["title"] and v["id"] not in load()[0]["test_videos"]), None); return v and v["id"]
        return next((u for c, u in self.meta().recent(x["platform"]) if t["mark"] in c.split("\n")), None)

    def send(self, x, ledger):
        t = self.words(x, ledger); old = x["before"]; e = None; pf = x["platform"]
        if old and old["status"] == "sending":
            got = self.find(x, t)
            if got: e = self.scheduled(x, got) if pf == "youtube" else entry(x, "posted", url=got)
        if e is None:
            tries = (old or {}).get("tries", 0) + 1
            if tries > LAST_TRY: self.fail(x, "it did not work three times", old); return
            f = self.files(f"{x['id']}.mp4" if x["kind"] == "long" else f"{x['id']}_reel{x['n']}.mp4")
            if pf == "instagram": ready = self.meta().ig_prepare(f, t["text"])          # still private
            elif pf == "facebook" and x["kind"] == "reel": ready = self.meta().fb_reel_prepare(f)
            why = self.stop(x, self.store.put(entry(x, "sending", tries=tries)))
            if why: self.store.put(entry(x, "retry", tries=tries - 1)); print("stopped:", why); return
            if pf == "youtube": e = self.scheduled(x, self.yt().upload(f, t, x["go"].astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")))
            elif pf == "instagram": e = entry(x, "posted", url=self.meta().ig_publish(ready))
            elif x["kind"] == "reel": e = entry(x, "posted", url=self.meta().fb_reel_publish(ready, t["text"]))
            else: e = entry(x, "posted", url=self.meta().fb_video(f, t["title"], t["text"]))
        self.store.put(e); self.changed = True
        if pf == "youtube": self.extras(x, e["url"][-11:])
        self.live.append(f"{NAMES[pf]}: {label(x)}, " + (f"goes public {x['go']:%d %b, %I:%M %p}" if e["status"] == "scheduled" else e["url"]))

    def stop(self, x, led): return allowed(x, load()[0], led)      # approval taken back, or paused, while the file was uploading

    def scheduled(self, x, vid): return entry(x, "scheduled", url="https://youtu.be/" + vid, at=x["go"].isoformat(timespec="minutes"))

    def extras(self, x, vid):
        """Thumbnail (long videos) and exact Hindi captions. A problem here is reported but does not stop the video."""
        spec = json.loads((ROOT / "studio/specs" / f"{x['id']}.json").read_text(encoding="utf-8"))
        jpg = next((p for p in (ROOT / "studio/assets/thumbs" / f"{x['id']}_thumb.jpg", ROOT / "studio/assets" / f"{x['id']}_thumb.jpg") if p.exists()), None)
        def lines():
            if x["kind"] == "long": return texts.timing(spec)[0]
            import cut_reels; return cut_reels.captions(spec, x["n"])
        jobs = [("captions", lambda: self.yt().captions(vid, texts.srt(lines())))]
        if x["kind"] == "long": jobs.insert(0, ("thumbnail", lambda: self.yt().thumbnail(vid, jpg)))
        if x["kind"] == "long":
            try: more = texts.translated(x["id"], lines())
            except (OSError, ValueError) as err: more = {}; self.say(f"{label(x)}: the translated subtitles could not be read ({err}).")
            for lang, scenes in more.items(): jobs.append((f"captions ({lang})", lambda lang=lang, scenes=scenes: self.yt().captions(vid, texts.srt(scenes), lang)))
        for name, fn in jobs:
            try: fn()
            except (ApiError, OSError, TypeError, ValueError) as err: self.say(f"{label(x)}: the YouTube {name} could not be added ({err}).")

    def fail(self, x, why, old=None):
        self.store.put(entry(x, "failed", tries=(old or {}).get("tries", 0))); self.changed = True; self.say(f"NOT posted on {NAMES[x['platform']]}: {label(x)}. Reason: {why}.")

    def follow(self, plan, ledger):
        """Scheduled YouTube videos: mark the ones that are public, and hold or release them when posting is paused or resumed."""
        for p in [p for p in ledger["posts"] if p["status"] == "scheduled"]:
            vid, at = p["url"][-11:], datetime.fromisoformat(p["at"]); st = self.yt().state(vid)
            x = {**p, "n": p.get("n", 0), "go": at, "item": next(v for v in plan["longs"] if v["id"] == p["id"])}
            if st is None: self.fail(x, "the video is no longer on YouTube")
            elif st["privacyStatus"] == "public":
                self.store.put(entry(x, "posted", url=p["url"])); self.changed = True; self.live.append(f"YouTube: {label(x)} is public. {p['url']}")
                if p["kind"] == "long":
                    it = x["item"]; own = it["playlist"]; both = [(own, None)] if "series" not in it else [(pl, place(it, plan, ledger) if pl == it.get("also", own) else None) for pl in (own, it.get("also")) if pl]
                    for pl, n in both:
                        try: self.yt().to_playlist(vid, texts.playlist(pl), n)
                        except ApiError as e: self.say(f"{label(x)}: could not be added to its playlist ({e}).")
            elif ledger.get("paused") and not p.get("held"): self.yt().schedule(vid, None); self.store.put({**p, "held": True}); self.changed = True
            elif p.get("held") and not ledger.get("paused"):
                go = max(at, self.now + timedelta(minutes=30)); self.yt().schedule(vid, go.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
                self.store.put(entry({**x, "go": go}, "scheduled", url=p["url"], at=go.isoformat(timespec="minutes"))); self.changed = True
            elif not p.get("held") and not p.get("late") and self.now > at + timedelta(hours=3):
                self.store.put({**p, "late": True}); self.say(f"{label(x)} should be public on YouTube by now but is still private. YouTube may have locked it.")

    def run(self, plan, ledger):
        self.follow(plan, ledger)
        for x in due(plan, self.store.read(), self.now):
            try: self.send(x, self.store.read())
            except texts.NotReady as e: self.say(f"NOT posted on {NAMES[x['platform']]}: {label(x)}. Reason: {e}.")
            except (ApiError, OSError, KeyError, IndexError) as e:
                why = str(e) if isinstance(e, ApiError) else type(e).__name__; print("problem:", label(x), x["platform"], why)
                now = next((p for p in self.store.read()["posts"] if key(p) == key(x)), None)
                if now is None: self.store.put(entry(x, "retry", tries=1))          # nothing was public yet: safe to try again
                elif now["status"] == "retry":
                    if now.get("tries", 0) + 1 >= LAST_TRY: self.fail(x, why, now)
                    else: self.store.put({**now, "tries": now.get("tries", 0) + 1})
                elif now["status"] == "sending" and now.get("tries", 0) >= LAST_TRY: self.fail(x, why, now)


def label(x): return x["item"]["title"] + (f", reel {x['n']}" if x["kind"] == "reel" else "")


def drive_files(folder):
    import apis
    have = {}
    def get(name):
        if "tok" not in have: have["tok"], have["ids"] = apis.drive_files()
        if name not in have["ids"]: raise texts.NotReady(f"{name} is not in Drive")
        out = Path(folder) / name
        return out if out.exists() else apis.drive_get(have["tok"], have["ids"][name], out)
    return get


def show(plan, ledger, now, days):
    """The next posts and a check of every text that can be checked today. Returns the number of problems."""
    bad, seen, p = 0, set(), Poster(None, now, None, None, None, print)
    led = {**ledger, "posts": ledger["posts"] + [{"id": v["id"], "kind": "long", "platform": "youtube", "url": "https://youtu.be/XXXXXXXXXXX"} for v in plan["longs"]]}
    first = min(x["at"] for x in items(plan)); end = max(now, first) + timedelta(days=days)
    for x in items(plan):
        if x["at"] > end: break
        why = allowed(x, plan, ledger); print(f"{x['at']:%a %d %b %H:%M}  {NAMES[x['platform']]:<9} {label(x)}" + (f"  [{why}]" if why else ""))
        if x["id"] in ledger["approved"] and (x["kind"] == "long" or (ROOT / "studio/reels" / f"{x['id']}.json").exists()):
            try: p.words(x, led)
            except texts.NotReady as e: bad += 1; print("    PROBLEM:", e)
    return bad


def main():
    import apis
    a, (plan, ledger), now = sys.argv[1:] or ["plan"], load(), datetime.now(IST); tmp = tempfile.mkdtemp()
    if a[0] == "plan": sys.exit(1 if show(plan, ledger, now, int(a[a.index("--days") + 1]) if "--days" in a else 14) else 0)
    if a[0] == "rehearse":
        m, f = apis.Meta(), drive_files(tmp)(f"{a[1]}_reel1.mp4"); m.ig_prepare(f, "Unpublished test"); print("Instagram accepted the reel. It was not published.")
        m.fb_reel_prepare(f); print("Facebook accepted the reel. It was not published."); y = apis.YouTube(); print("YouTube sign-in works,", len(y.recent()), "video(s) on the channel."); return
    if a[0] != "run": sys.exit(__doc__)
    p = Poster(Store(), now, apis.YouTube, apis.Meta, drive_files(tmp), lambda t: (print(t), apis.telegram("Python for AI: " + t)))
    try: p.run(plan, ledger)
    except (ApiError, subprocess.SubprocessError, KeyError, OSError) as e: apis.telegram(f"Python for AI: the hourly posting run stopped ({e if isinstance(e, ApiError) else type(e).__name__}). It tries again next hour."); sys.exit("The run stopped")
    finally:
        if p.live: apis.telegram("Python for AI\n" + "\n".join(p.live))
        if os.environ.get("GITHUB_OUTPUT"):
            with open(os.environ["GITHUB_OUTPUT"], "a") as f: f.write(f"changed={'yes' if p.changed else 'no'}\n")
    print("\n".join(p.live) or "Nothing was due.")


if __name__ == "__main__": main()
