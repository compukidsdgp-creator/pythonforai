import copy, json, shutil, sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import seo, texts
PLAN = seo.rd(seo.ROOT, "posting/plan.json", {})
FIRST = ["pfa_person_alert", "pfa_excel_dash", "pfa_phone_distraction", "pfa_weather_alert"]          # finished videos, so the tests do not depend on the plan's order
PLAN["longs"].sort(key=lambda v: FIRST.index(v["id"]) if v["id"] in FIRST else 9)


class YT:
    def __init__(self): self.v = {"title": "Old", "description": "Lead\n\nFree code: x", "tags": ["a"], "categoryId": "27", "defaultLanguage": "en", "publishedAt": "x"}; self.sent = []; self.b = {"title": "Python for AI", "description": "", "country": "IN", "unsubscribedTrailer": "keepme"}
    def get(self, path, **p): return {"items": [{"id": "C", "brandingSettings": {"channel": self.b}, "snippet": self.v}]}
    def send(self, m, path, body, **p): self.sent.append((path, body)); self.v = {**self.v, **body.get("snippet", {})}


@pytest.fixture
def root(tmp_path):
    (tmp_path / "seo").mkdir(); shutil.copytree(seo.ROOT / "posting", tmp_path / "posting"); return tmp_path


def led(*ids): return {"posts": [{"id": i, "kind": "long", "platform": "youtube", "status": "posted", "url": f"https://youtu.be/{n:011d}"} for n, i in enumerate(ids)]}


def test_built_videos_score_and_texts_are_allowed():
    s = seo.score(PLAN); assert len(s) >= 4 and all(v["score"] >= 90 for v in s)
    c = seo.rd(seo.ROOT, "posting/channel.json", {}); assert len(c["description"]) <= 1000 and len(seo.keywords(c["keywords"])) <= 500
    texts.check(json.dumps(c, ensure_ascii=False), 99999, "x")
    for v in PLAN["longs"]: p = texts.playlist(v["playlist"]); assert len(p["title"]) <= 100 and p["description"]


def test_next_prefers_the_same_playlist_and_runs_once(root):
    l = led("pfa_person_alert", "pfa_excel_dash", "pfa_phone_distraction"); f = seo.follow(PLAN, l)
    assert f["pfa_person_alert"]["to"] == "pfa_phone_distraction" and f["pfa_excel_dash"]["to"] == "pfa_phone_distraction" and "pfa_phone_distraction" not in f
    assert [c["kind"] for c in seo.changes(PLAN, l, root=root)] == ["next"]
    y = YT(); seo.apply("next", "all", y, PLAN, l, root); assert len(y.sent) == 2 and y.v["tags"] == ["a"] and y.v["title"] == "Old" and "publishedAt" not in y.sent[0][1]["snippet"] and not seo.changes(PLAN, l, root=root)
    a = seo.with_next(seo.with_next("Lead\n\nFree code: x", "Watch next: A u"), "Watch next: B u"); assert a == "Lead\n\nWatch next: B u\n\nFree code: x"


def test_channel_keeps_other_settings_and_then_stops_asking(root):
    y = YT(); assert seo.changes(PLAN, led(), {"description": "", "keywords": ""}, root)[0]["kind"] == "channel"
    seo.apply("channel", "page", y, PLAN, led(), root); b = y.sent[0][1]["brandingSettings"]["channel"]; assert b["unsubscribedTrailer"] == "keepme"
    assert not seo.changes(PLAN, led(), b, root)


def test_title_needs_a_waiting_change(root):
    with pytest.raises(ValueError): seo.apply("title", "t1", YT(), PLAN, led(), root)
    (root / "seo/changes.json").write_text(json.dumps([{"id": "t1", "video": "v", "old": "Old", "new": "New"}])); y = YT(); seo.apply("title", "t1", y, PLAN, led(), root); assert y.v["title"] == "New" and "Lead" in y.v["description"]
    with pytest.raises(ValueError): seo.apply("title", "t1", YT(), PLAN, led(), root)


def test_judging_waits_for_enough_numbers():
    r = seo.judge([{"views": 10, "watched": 5, "shown": 40, "click": 0.1}, {"views": 900, "watched": 20, "shown": 9000, "click": 1.2}, {"views": 900, "watched": 55, "shown": 9000, "click": 6}]); assert [len(x["why"]) for x in r] == [0, 2, 0] and seo.pct(.05) == 5


def test_new_ideas():
    f = seo.ideas([{"words": w} for w in ("excel sales dashboard", "face recognition attendance system", "python")], {"longs": PLAN["longs"]}, []); assert [x["new"] for x in f] == [False, True, False]


def test_click_numbers_add_up_and_the_job_starts_once():
    made = []
    def call(url, tok, data=None, headers=None, **p):
        if url.endswith("reportTypes"): return {"reportTypes": [{"id": "channel_basic_a3"}, {"id": "channel_reach_basic_a1"}]}
        if url.endswith("/jobs"):
            if data: made.append(1); return {}
            return {"jobs": [{"id": "J", "reportTypeId": "channel_reach_basic_a1"}] if made else []}
        return {"reports": [{"startTime": "1", "createTime": "a", "downloadUrl": "old"}, {"startTime": "1", "createTime": "b", "downloadUrl": "d1"}, {"startTime": "2", "createTime": "c", "downloadUrl": "d2"}]}
    H = "date,video_id,video_thumbnail_impressions,video_thumbnail_impressions_ctr\n"; raw = {"d1": H + "1,v,100,0.10\n", "d2": H + "2,v,300,0.02\n"}
    assert seo.clicks("t", call) is None and made == [1]
    n = seo.clicks("t", call, raw.__getitem__); assert n["v"][0] == 400 and seo.rate(*n["v"]) == 4.0 and made == [1] and seo.rate(None, 0) is None
