import copy, json, sys
from datetime import datetime, timedelta
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import apis, post, reels, texts
from apis import ApiError

V = "pfa_person_alert"
PLAN = post.load()[0]
FIRST = ["pfa_person_alert", "pfa_excel_dash", "pfa_phone_distraction", "pfa_weather_alert"]          # finished videos, so the tests do not depend on the plan's order
PLAN["longs"].sort(key=lambda v: FIRST.index(v["id"]) if v["id"] in FIRST else 9)
at = lambda s: datetime.strptime(s, "%Y-%m-%d %H:%M").replace(tzinfo=post.IST)
LAUNCH = at("2027-02-02 18:00")


def world(audit=True, reels_ok=True, **kw):
    plan = copy.deepcopy(PLAN); plan["posting"]["switched_on"] = audit
    ids = [v["id"] for v in plan["longs"][:4]]
    return plan, {"approved": {i: "2026-12-26" for i in ids}, "reels_built": {i: [1, 2, 3] for i in ids}, "reels_approved": {i: "x" for i in ids} if reels_ok else {}, "paused": False, "posts": [], **kw}


class Store:
    def __init__(self, led): self.led, self.log = led, []
    def read(self): return copy.deepcopy(self.led)
    def put(self, e):
        self.led["posts"] = [p for p in self.led["posts"] if post.key(p) != post.key(e)] + [e]; self.log.append(e["status"]); return self.read()


class Fake:
    """All platforms. Counts everything that becomes public or is uploaded."""
    def __init__(self): self.n, self.out, self.public, self.break_at, self.at = 0, [], set(), None, {}
    def hit(self, what):
        if self.break_at == what: raise ApiError("broken")
    def upload(self, f, t, when): self.hit("upload"); self.n += 1; v = f"vid{self.n:08d}"; self.out.append(("youtube", t["title"])); self.at[v] = when; return v
    def state(self, v): return {"privacyStatus": "public" if v in self.public else "private"}
    def schedule(self, v, w): self.at[v] = w
    def recent(self, pf=None): return [{"id": "vid00000001", "title": t} for p, t in self.out if p == "youtube"] if pf is None else [(t, "https://x/1") for p, t in self.out if p == pf]
    def thumbnail(self, *a): pass
    def captions(self, *a): pass
    def to_playlist(self, *a): self.hit("list")
    def ig_prepare(self, f, c): self.hit("prepare"); return c
    def ig_publish(self, c): self.out.append(("instagram", c)); self.hit("after"); return "https://i/1"
    def fb_reel_prepare(self, f): return "9"
    def fb_reel_publish(self, v, t): self.out.append(("facebook", t)); return "https://f/9"
    def fb_video(self, f, a, b): self.out.append(("facebook", b)); return "https://f/8"


def go(plan, store, fake, now, monkeypatch=None):
    said = []; p = post.Poster(store, now, lambda: fake, lambda: fake, lambda n: n, said.append); p.stop = lambda x, led: post.allowed(x, plan, led)
    p.run(plan, store.read()); return said


def test_nothing_goes_out_when_it_should_not():
    for kw, now in (({"audit": False}, LAUNCH), ({}, LAUNCH - timedelta(days=9)), ({"approved": {}}, LAUNCH), ({"paused": True}, LAUNCH)):
        plan, led = world(**kw); f = Fake(); go(plan, Store(led), f, now + timedelta(days=0)); assert not f.out
    assert post.load()[0]["posting"]["switched_on"] in (True, False)


def test_full_month_once_each_and_never_two_reels_a_day():
    plan, led = world(); s, f, now, days = Store(led), Fake(), at("2027-01-30 08:00"), {}
    while now < at("2027-03-05 00:00"):
        before = len(f.out); f.public |= {v for v, w in f.at.items() if w and datetime.fromisoformat(w.replace("Z", "+00:00")) <= now}
        go(plan, s, f, now)
        for pf, t in f.out[before:]:
            if pf == "instagram": days.setdefault(now.date(), []).append(t)
        now += timedelta(hours=1)
    posted = [p for p in s.led["posts"] if p["status"] == "posted"]
    assert len(posted) == 4 * (2 + 9) == len(f.out) and all(len(v) == 1 for v in days.values()) and min(days) == at("2027-02-03 00:00").date()


def test_reels_need_their_own_approval_and_the_video_first():
    plan, led = world(reels_ok=False); s, f = Store(led), Fake()
    s.put({"id": V, "kind": "long", "platform": "youtube", "status": "posted", "date": "2027-02-02", "url": "https://youtu.be/aaaaaaaaaaa"}); go(plan, s, f, at("2027-02-03 20:00")); assert not f.out
    plan, led = world(); s = Store(led); s.led["approved"].pop("pfa_excel_dash"); f = Fake(); go(plan, s, f, at("2027-02-04 20:00")); assert {p for p, _ in f.out} == {"youtube"}


def test_crash_after_publishing_is_not_posted_twice():
    plan, led = world(); s, f = Store(led), Fake(); f.break_at = "after"
    s.put({"id": V, "kind": "long", "platform": "youtube", "status": "posted", "date": "2027-02-02", "url": "https://youtu.be/aaaaaaaaaaa"})
    for h in (19, 20, 21): go(plan, s, f, at(f"2027-02-03 {h}:30"))
    assert sum(p == "instagram" for p, _ in f.out) == 1 and next(p for p in s.led["posts"] if p["platform"] == "instagram")["status"] == "posted"


def test_three_failures_stop_and_tell_the_owner():
    plan, led = world(); s, f, said = Store(led), Fake(), []; f.break_at = "upload"
    for h in range(8): said += go(plan, s, f, LAUNCH - timedelta(hours=10 - h))
    assert next(p for p in s.led["posts"] if p["id"] == V)["status"] == "failed" and len([t for t in said if "Person" in t]) == 1 and not f.out


def test_pause_holds_and_resume_releases():
    plan, led = world(); s, f = Store(led), Fake(); go(plan, s, f, LAUNCH - timedelta(hours=20)); v = "vid00000001"; assert f.at[v]
    s.led["paused"] = True; go(plan, s, f, LAUNCH - timedelta(hours=5)); assert f.at[v] is None and s.led["posts"][0]["held"]
    s.led["paused"] = False; go(plan, s, f, LAUNCH + timedelta(hours=5)); assert f.at[v] == "2027-02-02T18:00:00Z" and "held" not in s.led["posts"][0]


def test_every_ready_text_is_allowed():
    plan, led = world(audit=False); assert post.show(plan, led, LAUNCH, 40) == 0
    for v in list(led["approved"]):
        spec = json.loads((post.ROOT / f"studio/specs/{v}.json").read_text()); it = next(x for x in plan["longs"] if x["id"] == v); t = texts.long_youtube(it, spec, *texts.timing(spec))
        assert "00:00 " in t["description"] and "projects/" in t["description"] and "pythonforai.in/blog/" in t["description"] and "Python for AI\n" not in t["description"]
        for r in json.loads((post.ROOT / f"studio/reels/{v}.json").read_text())["reels"]:
            i, y = texts.reel(it, spec, r, "instagram", "https://youtu.be/x"), texts.reel(it, spec, r, "youtube", "https://youtu.be/x")
            assert "http" not in i["text"] and "#shorts" not in i["text"] and "#shorts" in y["title"] and "https://youtu.be/x" in y["description"]


def test_other_languages_go_up_with_the_video(tmp_path, monkeypatch):
    v = next(v for v in PLAN["longs"] if v["id"] == "pfa_phone_app"); s = json.loads((texts.ROOT / "studio/specs/pfa_phone_app.json").read_text(encoding="utf-8"))
    s["seo"]["bn"] = {"title": "মোবাইল দিয়ে App বানান", "lead": ["প্রথম লাইন।"]}
    sc, total = texts.timing(s); t = texts.long_youtube(v, s, sc, total)
    assert t["bn"]["title"].startswith("মোবাইল") and t["bn"]["description"].startswith("প্রথম লাইন।") and "ফ্রি কোড: https" in t["bn"]["description"] and "फ़्री कोड: https" in t["hi"]["description"]
    d = tmp_path / "studio/bengali"; d.mkdir(parents=True); full = {x["id"]: ["লাইন"] * len(x["say"]) for x in s["scenes"]}; f = d / "pfa_phone_app.json"
    f.write_text(json.dumps(full), encoding="utf-8"); c = texts.translated("pfa_phone_app", sc, tmp_path); assert list(c) == ["bn"] and texts.srt(c["bn"]).count("-->") == sum(map(len, full.values()))
    f.write_text(json.dumps({"hook": ["লাইন"]}), encoding="utf-8"); assert not texts.translated("pfa_phone_app", sc, tmp_path)      # half finished: not used
    from apis import YouTube; import apis; sent = []; y = YouTube.__new__(YouTube); y.h = {}
    def fake(m, u, h, data=None, want_headers=False): sent.append((u, data)); return ({}, {"Location": "https://x"}) if want_headers else {"id": "abc"}
    monkeypatch.setattr(apis, "http", fake); f.write_text("x"); y.upload(f, t, "2027-02-05T12:30:00Z"); assert set(json.loads(sent[0][1])["localizations"]) == {"hi", "bn"}
    y.captions("abc", "1", "bn"); assert b'"language": "bn"' in sent[-1][1]


def test_banned_words_and_paid_tools():
    for bad in ("IPL match predictor", "Dream11 team", "satta tips", "guaranteed profit"):
        with pytest.raises(texts.NotReady): texts.check(bad, 99, "x")
    texts.check("Can Python predict a T20 match?", 99, "x")
    with pytest.raises(texts.NotReady): texts.check("Classes in Durgapur", 99, "x")
    with pytest.raises(texts.NotReady): texts.cost_line({"playlist": "19 AI Website Lab"}, {})
    assert "not free" in texts.cost_line({"playlist": "18 Gen"}, {"cost": "paid"})


def test_new_cut_needs_new_approval_and_posted_reels_stay():
    _, led = world(); reels.built(led, V, [1, 2, 3]); assert V not in led["reels_approved"]
    led["posts"] = [{"id": V, "kind": "reel", "n": 1, "platform": "facebook", "status": "posted"}]
    with pytest.raises(SystemExit): reels.built(led, V, [1])


def test_reels_follow_the_owners_structure():
    import cut_reels as K, render
    for v in ("pfa_person_alert", "pfa_excel_dash", "pfa_phone_distraction", "pfa_weather_alert"):
        spec, d = render.load(v), K.load(v); scenes = render.timeline(spec)[0]; kinds = [r["kind"] for r in d["reels"]]; assert kinds[0] == "hook" and len(set(kinds)) == 3 and set(kinds) <= {"hook", "value", "teaser", "mistake", "trick"}
        for r in d["reels"]:
            _, at, end, total = K.plan(spec, r); s = K.shots(r, d["views"], scenes, at, end); K.check(r, at, end, total, [x[0] for x in s])
            assert len(r["say"]) == len(r["screen"]) == len(r["shots"]) == 8 and all(abs(a[1] - b[0]) < .01 for a, b in zip(s, s[1:])) and texts.srt(K.captions(spec, r["n"])).count("-->") >= 8
    with pytest.raises(ValueError): K.check(r, [0, 5, 6, 7, 8, 9, 10, 11], 30, 32.6, [0])


def test_errors_never_show_a_token(monkeypatch):
    import io, urllib.error
    def boom(*a, **k): raise urllib.error.HTTPError("https://graph.facebook.com/x?access_token=SECRET", 400, "SECRET", {}, io.BytesIO(b'{"error":{"code":190,"message":"SECRET"}}'))
    monkeypatch.setattr(apis.urllib.request, "urlopen", boom)
    with pytest.raises(ApiError) as e: apis.http("GET", "https://graph.facebook.com/x?access_token=SECRET")
    assert "SECRET" not in str(e.value) and "190" in str(e.value)


def test_freelancer_series_has_its_own_order(monkeypatch):
    S = sorted((v for v in PLAN["longs"] if "series" in v), key=lambda v: v["series"]); assert [v["series"] for v in S] == list(range(1, len(S) + 1)) and S[-1]["id"] == "pfa_business_os"
    assert all("37 " in v["playlist"] + v.get("also", "") for v in S) and PLAN["longs"].index(S[-1]) == max(map(PLAN["longs"].index, S))          # the final video comes after all its parts
    led = {"posts": [{"id": i, "kind": "long", "platform": "youtube", "status": "posted"} for i in ("pfa_gst_invoice", "pfa_sales_tracker", "pfa_jarvis")]}
    assert post.place(S[0], PLAN, led) == 0 and post.place(next(v for v in S if v["id"] == "pfa_payment_reminders"), PLAN, led) == 1
    from apis import YouTube; y = YouTube.__new__(YouTube); sent = []; monkeypatch.setattr(y, "get", lambda *a, **k: {"items": [{"id": "P", "snippet": {"title": "T"}}]}, raising=False)
    def send(m, w, d, part): sent.append(d["snippet"]); 
    monkeypatch.setattr(y, "send", send, raising=False); y.to_playlist("v", {"title": "T"}); y.to_playlist("v", {"title": "T"}, 2); assert "position" not in sent[0] and sent[1]["position"] == 2
