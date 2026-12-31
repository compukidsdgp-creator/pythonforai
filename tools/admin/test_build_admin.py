import json, sys
from datetime import date, timedelta
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).parent))
import build_admin as b

PLAN = json.loads((b.ROOT / "posting/plan.json").read_text(encoding="utf-8"))
for _v in PLAN["longs"]: _v.pop("update", None)      # the tests do not depend on which videos get a new version
FIRST = ["pfa_person_alert", "pfa_excel_dash", "pfa_phone_distraction", "pfa_weather_alert"]          # finished videos, so the tests do not depend on the plan's order
PLAN["longs"].sort(key=lambda v: FIRST.index(v["id"]) if v["id"] in FIRST else 9)
EMPTY = {"approved": {}, "reels_built": {}, "posts": []}


def test_plan_ids_unique_and_ledger_valid():
    ids = [v["id"] for v in PLAN["longs"]]
    assert len(ids) == len(set(ids))
    for p in json.loads((b.ROOT / "posting/ledger.json").read_text())["posts"]:
        assert p["id"] in ids and p["kind"] in ("long", "reel")
        assert p["platform"] in (b.LONG_PLATFORMS if p["kind"] == "long" else b.REEL_PLATFORMS)
        assert p["status"] in ("scheduled", "posted", "failed")


def test_seal_roundtrip_and_wrong_password():
    v = b.seal({"x": "नमस्ते"}, "a-long-password-1")
    assert b.unseal(v, "a-long-password-1") == {"x": "नमस्ते"}
    with pytest.raises(Exception):
        b.unseal(v, "another-password-2")


def test_password(monkeypatch):
    monkeypatch.delenv("ADMIN_PASSWORD", raising=False)
    monkeypatch.setenv("YT_CLIENT_SECRET", "s1")
    p = b.password()
    assert len(p) == 29 and "s1" not in p and p == b.password()
    monkeypatch.setenv("ADMIN_PASSWORD", "short")
    with pytest.raises(SystemExit):
        b.password()


def test_no_dates_before_launch_is_set():
    t = b.tracker(dict(PLAN, launch_date=None), EMPTY)
    assert all(c["date"] is None for v in t["longs"] + t["reels"] for c in v["cells"].values())


def test_dates_and_stages():
    vid = PLAN["longs"][0]["id"]
    post = {"id": vid, "kind": "long", "platform": "youtube", "status": "posted", "date": "2027-04-06", "url": "https://youtu.be/x"}
    t = b.tracker(dict(PLAN, launch_date="2027-04-06"), dict(EMPTY, posts=[post]))
    assert t["longs"][0]["cells"]["blog"]["date"] == "2027-04-06"
    assert t["longs"][1]["cells"]["youtube"]["date"] == "2027-04-09"
    assert t["longs"][0]["stage"] == "Posting" and t["longs"][1]["stage"] == "Your approval"
    assert len(t["reels"]) == 3 * len(PLAN["longs"]) and t["recent"][0]["title"]


def test_guard_hides_details():
    def boom():
        raise ValueError("SECRET")
    assert "SECRET" not in json.dumps(b.guard(boom))


def test_leak_scan(tmp_path):
    import subprocess
    subprocess.run(["git", "init", "-q"], cwd=tmp_path)
    (tmp_path / "a.txt").write_text("ghp_" + "a" * 36)
    subprocess.run(["git", "add", "."], cwd=tmp_path)
    assert b.scan_files(tmp_path)["leaks"] == [["a.txt", "GitHub token"]]


def fake(monkeypatch, routes):
    def call(url, token=None, data=None, headers=None, **p):
        for key, val in routes:
            if key in url and (p.get("metric", "") or "").startswith(val[0]):
                if val[1] is None:
                    raise b.ApiError("HTTP 400")
                return val[1]
        raise b.ApiError("HTTP 404")
    monkeypatch.setattr(b, "call", call)


def test_meta_views_and_missing_insights(monkeypatch):
    monkeypatch.setenv("META_PAGE_TOKEN", "T")
    pid = json.loads((b.ROOT / "posting/meta.json").read_text())["page_ids"][0]
    page = {"data": [{"id": pid, "name": "Any name", "access_token": "P", "instagram_business_account": {"id": "9"}}]}
    series = {"data": [{"values": [{"end_time": "2026-12-24T08:00:00+0000", "value": 5}, {"end_time": "2026-12-25T08:00:00+0000", "value": 7}]}]}
    base = [("me/accounts", ("", page))]
    info = [("/9", ("", {"username": "pythonforaidotin", "followers_count": 3, "media_count": 0})), ("com/" + pid, ("", {"followers_count": 12}))]
    fake(monkeypatch, base + [(f"/{pid}/insights", ("page_media_view", series)), ("/9/insights", ("reach", series)),
                              ("insights", ("", None)), ("/media", ("", {"data": []})), ("published_posts", ("", {"data": []}))] + info)
    fb, ig = b.meta()
    assert fb["status"] == ig["status"] == "ok" and fb["kpis"][1][1] == 12 and ig["daily"][1] == ["2026-12-25", 7]
    fake(monkeypatch, base + [("insights", ("", None)), ("/media", ("", {"data": []})), ("published_posts", ("", {"data": []}))] + info)
    fb, ig = b.meta()
    assert fb["status"] == ig["status"] == "limited" and "read_insights" in fb["note"]


def test_approve_rules():
    import approve as a
    plan = {"longs": [{"id": "done", "title": "D", "finished": "2026-12-25"}, {"id": "new", "title": "N"}]}
    led = {"approved": {}, "posts": []}
    assert a.decide(plan, led, "done", "approve", "2026-12-26") == "D" and led["approved"] == {"done": "2026-12-26"}
    a.decide(plan, led, "done", "undo", "x")
    assert led["approved"] == {}
    led["posts"] = [{"id": "done", "status": "posted"}]
    for vid, dec in (("new", "approve"), ("other", "approve"), ("done", "undo"), ("done", "x")):
        with pytest.raises(ValueError):
            a.decide(plan, led, vid, dec, "x")


def test_no_drive_keys_is_not_an_error(monkeypatch):
    for k in ("DRIVE_CLIENT_ID", "DRIVE_CLIENT_SECRET", "DRIVE_REFRESH_TOKEN"):
        monkeypatch.delenv(k, raising=False)
    assert b.drive_links()[0] == {}


def test_plan_and_pipeline_agree():
    plan = json.loads((b.ROOT / "posting/plan.json").read_text(encoding="utf-8"))
    topics = {t["id"]: t for t in json.loads((b.ROOT / "plan/pipeline.json").read_text(encoding="utf-8"))["topics"] if t["id"]}
    days = b.slots(plan["launch_date"], plan["long_days"], len(plan["longs"]))
    for v, d in zip(plan["longs"], days):
        assert topics[v["id"]]["date"] == d.isoformat(), v["id"]
        assert v.get("finished") or date.fromisoformat(v["build_on"]) < d - timedelta(days=7), v["id"]


def test_development_view(monkeypatch):
    monkeypatch.setattr(b, "today", lambda: date(2027, 1, 26))
    t = b.tracker(PLAN, dict(EMPTY, approved={"pfa_person_alert": "2026-12-26"}))
    by = {v["id"]: v for v in t["longs"]}
    done, plan = by["pfa_person_alert"], {v["id"]: v for v in PLAN["longs"]}
    assert done["dev"] == "Finished" and done["steps"] == [True] * 8 + [False] and len(t["step_names"]) == 9
    assert b.development({"build_on": "2027-01-25"}, [False], None, b.today()) == "Behind"
    assert b.development({"build_on": "2027-01-26"}, [False], None, b.today()) == "Today"
    assert b.development({"build_on": "2027-01-28"}, [False], None, b.today()) == "This week"
    assert b.development({"build_on": "2027-01-28"}, [True], None, b.today()) == "In work"
    shown = [x["id"] for p in t["playlists"] for x in p["topics"] if x["id"]]
    assert sorted(shown) == sorted([*plan, *(v["id"] for v in PLAN["longs"] if v.get("also"))]) and all(p["youtube"] for p in t["playlists"])


def test_old_version_waits_for_the_new_one(monkeypatch):
    """The owner sees only the newest version. Ten days before its date an old one comes back, so that no date stays empty."""
    plan = json.loads(json.dumps(PLAN)); v = plan["longs"][1]; v.update(update=True, finished="2026-12-26")
    day = b.slots(plan["launch_date"], plan["long_days"], 2)[1]
    for now, stage in ((day - timedelta(days=30), "New version coming"), (day - timedelta(days=5), "Your approval")):
        monkeypatch.setattr(b, "today", lambda: now)
        t = b.tracker(plan, dict(EMPTY, reels_built={v["id"]: [1, 2, 3]}))
        assert t["longs"][1]["stage"] == stage and all(r["stage"] == stage for r in t["reels"] if r["id"] == v["id"])
