import json, sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comments as c
PLAN = c.rd(c.ROOT, "posting/plan.json", {}); LED = {"posts": [{"id": "pfa_person_alert", "kind": "long", "platform": "youtube", "status": "posted", "url": "https://youtu.be/AAAAAAAAAAA"}]}
C = lambda i, who, text, t: {"id": i, "snippet": {"authorChannelId": {"value": who}, "authorDisplayName": "@" + who, "textOriginal": text, "publishedAt": f"2027-02-0{t}T00:00:00Z"}}
T = lambda top, *r, n=None: {"snippet": {"videoId": "AAAAAAAAAAA", "topLevelComment": top, "totalReplyCount": n if n is not None else len(r)}, "replies": {"comments": list(r)}}


class YT:
    def __init__(self): self.sent = []
    def get(self, path, **p): return {"items": [1]}
    def send(self, m, path, body, **p): self.sent.append((path, body)); return {"id": "NEW"}


def test_finds_open_comments_also_under_the_pinned_one():
    th = [T(C("aaaaaaaaaaaa", "x", "hi", 1)), T(C("bbbbbbbbbbbb", "x", "q", 1), C("bbbbbbbbbbbb.1", "ME", "a", 2)), T(C("cccccccccccc", "x", "q", 1), C("c.1", "ME", "a", 2), C("cccccccccccc.2", "x", "again", 3)),
          T(C("dddddddddddd", "ME", "Free code", 1), C("dddddddddddd.1", "y", "under pinned", 2)), T(C("eeeeeeeeeeee", "z", "win at http://spam.example", 4)), T(C("ffffffffffff", "z", "old", 1))]
    r = c.collect(lambda p, **k: {"items": th}, "ME", c.videos(PLAN, LED), {"done": {"ffffffffffff": {}}}, [{"id": "aaaaaaaaaaaa", "text": "hi", "draft": "kept"}])
    d = {x["id"]: x for x in r}; assert set(d) == {"aaaaaaaaaaaa", "cccccccccccc.2", "dddddddddddd.1", "eeeeeeeeeeee"} and d["aaaaaaaaaaaa"]["draft"] == "kept" and d["dddddddddddd.1"]["pinned"] and d["eeeeeeeeeeee"]["spam"] and r[0]["id"] == "eeeeeeeeeeee"


def test_an_answer_must_stand_in_the_guide():
    f = c.facts("pfa_person_alert"); assert "Every tool is free." in f and "</" not in f and "<code" not in f
    assert [c.tongue(t)[:7] for t in ("Bhai bahut badhiya", "सर क्या", "Nice video")] == ["Hindi w", "Hindi, ", "English"]
    q = lambda e, k="question", r="Yes": c.settle({"kind": k, "evidence": e, "reply": r}, {"link": "https://pythonforai.in/a"}, f)
    assert q("Every tool is free.")["draft"] == "Yes" and q("Every tool is free.")["from"] and q("It runs on a phone without a laptop.")["draft"] == "" and q("")["draft"] == "" and q("free")["draft"] == ""
    assert q("", "other")["draft"] == "" and q("", "error", "Send the error")["draft"].endswith("/a") and not q("", "praise", "Thanks")["ask"]
    assert c.clean("See https://evil.example or call 98765 43210 now") == "See or call now" and c.clean("Come to Durgapur") == ""


def test_a_broken_model_changes_nothing():
    x = [{"draft": "", "spam": False, "link": "", "text": "x"}, {"draft": "", "spam": True}]
    def boom(): raise OSError()
    assert c.draft(x, start=boom) == 0 and "kind" not in x[0] and c.draft(x, start=lambda: None, ask=lambda q, s: {"reply": "ok", "kind": "praise", "evidence": ""}) == 1 and not x[1]["draft"]


def test_reply_goes_once_and_to_the_right_thread(tmp_path):
    (tmp_path / "seo").mkdir(); y = YT(); c.act("reply", "cccccccccccc.2", " Thanks ", y, PLAN, LED, tmp_path); assert y.sent == [("comments", {"snippet": {"parentId": "cccccccccccc", "textOriginal": "Thanks"}})]
    for a in (("reply", "cccccccccccc.2", "again"), ("reply", "gggggggggggg", " "), ("nothing", "x", "y")):
        with pytest.raises(ValueError): c.act(*a, y, PLAN, LED, tmp_path)
    c.act("skip", "gggggggggggg", "", None, PLAN, LED, tmp_path); assert len(y.sent) == 1 and "Thanks" not in (tmp_path / c.STATE).read_text()


def test_first_comment_then_pin(tmp_path):
    (tmp_path / "seo").mkdir(); f = c.firsts(PLAN, LED, {}); assert len(f) == 1 and "pythonforai.in/blog/" in f[0]["text"] and not f[0]["posted"]; y = YT()
    c.act("first", "pfa_person_alert", f[0]["text"], y, PLAN, LED, tmp_path); s = json.loads((tmp_path / c.STATE).read_text()); assert c.firsts(PLAN, LED, s)[0]["posted"]
    with pytest.raises(ValueError): c.act("first", "pfa_person_alert", "x", y, PLAN, LED, tmp_path)
    c.act("pinned", "pfa_person_alert", "", None, PLAN, LED, tmp_path); assert not c.firsts(PLAN, LED, json.loads((tmp_path / c.STATE).read_text())) and len(y.sent) == 1
