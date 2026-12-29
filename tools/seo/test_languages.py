import json, sys
from datetime import date
from pathlib import Path
import pytest
sys.path[:0] = [str(Path(__file__).parent), str(Path(__file__).resolve().parents[1] / "admin")]
import languages as l, save
P = json.loads((l.ROOT / "plan/languages.json").read_text(encoding="utf-8"))
T = lambda us, bd, ind, **kw: {"trend": {"US": us, "CA": 0, "BD": bd, "IN": ind}, **kw}


def test_every_planned_video_has_a_known_topic():
    ids = [v["id"] for v in json.loads((l.ROOT / "posting/plan.json").read_text(encoding="utf-8"))["longs"]]
    assert not set(ids) - set(P["videos"]), "add the new video to plan/languages.json"
    assert all(v["topic"] in P["topics"] or v["topic"] == "" and set(v["no"]) == {"en", "bn"} for v in P["videos"].values())


def test_rules():
    v = lambda g, d: l.verdict(g, d)[0]
    assert v("en", T(40, 0, 20, en={"views": 20000})) == "yes" and v("en", T(40, 0, 20, en={"views": 19999})) == "no"
    assert v("en", T(20, 0, 24, en={"views": 60000})) == "yes" and v("en", T(20, 0, 24, en={"views": 40000})) == "no"
    assert v("en", T(10, 0, 40)) == "no" and v("en", T(40, 0, 20)) == "soon" and v("en", {}) == "soon"
    assert v("bn", T(0, 5, 60, bn={"views": 20000})) == "yes" and v("bn", T(0, 5, 60, bn={"views": 12000})) == "no" and v("bn", T(0, 60, 25, bn={"views": 12000})) == "yes"
    assert v("bn", T(0, 5, 60)) == "soon"


def repo(tmp_path, **files):
    base = {"plan/languages.json": {"topics": {"t": {"name": "T", "trend": "t", "en": "t", "bn": "t"}}, "videos": {"v": {"topic": "t"}}}, "plan/language_demand.json": {"t": T(40, 5, 20, en={"views": 90000}, bn={"views": 5})},
            "posting/plan.json": {"longs": [{"id": "v"}]}, "posting/ledger.json": {"posts": []}, "posting/language_status.json": {}}
    for k, x in {**base, **files}.items(): f = tmp_path / k; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(json.dumps(x))
    return tmp_path


def test_stages_and_the_owners_choice(tmp_path):
    post = {"posts": [{"id": "v", "kind": "long", "platform": "youtube", "status": "scheduled", "url": "https://youtu.be/abcdefghijk"}]}; r = repo(tmp_path); st = lambda **k: l.plan(r, **k)["v"]
    assert st()["en"]["stage"] == "To make" and st()["bn"]["stage"] == "Not needed" and st(files=["v_english.mp3"])["en"]["stage"] == "Ready, waits for upload"
    repo(tmp_path, **{"posting/ledger.json": post}); assert st(files=["v_english.mp3"])["en"]["stage"] == "Ready for you"
    save.save(r, "language", "v/en/done", "done", "2027-02-02"); assert st(files=["v_english.mp3"])["en"]["stage"] == "Added"
    save.save(r, "language", "v/en/done", "undo", "2027-02-02"); save.save(r, "language", "v/en/pick", "skip", "2027-02-02"); save.save(r, "language", "v/bn/pick", "add", "2027-02-02")
    assert st()["en"]["stage"] == "Not needed" and st()["bn"]["stage"] == "To make"
    for bad in (("v/en/pick", "done"), ("v/fr/pick", "add"), ("x/en/pick", "add"), ("v/en", "add"), ("v/en/pick/x", "add")):
        with pytest.raises(ValueError): save.save(r, "language", *bad, "2027-02-02")


def test_real_viewers_decide_after_launch(tmp_path):
    r = repo(tmp_path); g = lambda n, bd: l.plan(r, regions={"v": {"all": n, "BD": bd}})["v"]["bn"]["want"]
    assert g(1000, 200) and not g(1000, 100) and not g(100, 60)


def test_only_missing_or_old_numbers_are_measured():
    p = {"topics": {"t": {"name": "T", "trend": "t", "en": "t", "bn": "t"}}, "videos": {"v": {"topic": "t"}}}; now = date(2027, 1, 1); fresh = {"day": "2026-12-28"}; k = lambda d: [j[1] for j in l.due(p, {"t": d}, now)]
    full = T(40, 5, 20, en=fresh, bn=fresh); full["trend"]["day"] = "2026-12-28"
    assert k({}) == ["trend", "en", "bn"] and k(full) == [] and k({**full, "en": {"day": "2026-09-01"}}) == ["en"]


def test_bengali_counts_only_bangla_videos():
    m = {"long_median": 103078, "long_top": 9, "found": 30, "bangla": 4, "bangla_median": 50000, "bangla_top": 60000}; d = date(2027, 1, 1)
    assert l.number("bn", m, d)["views"] == 0 and l.number("bn", {**m, "bangla": 5}, d)["views"] == 50000 and l.number("en", m, d)["views"] == 103078
