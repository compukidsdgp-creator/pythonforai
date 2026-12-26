import json, re, shutil, sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).parent))
import build_admin as b, save as s

R = json.loads((b.ROOT / "promote/recipients.json").read_text(encoding="utf-8"))
M = json.loads((b.ROOT / "promote/emails.json").read_text(encoding="utf-8"))


def test_recipients_are_complete_and_unique():
    for k in ("id", "org", "email"): assert len({r[k].lower() for r in R}) == len(R)
    for r in R:
        assert re.fullmatch(r"r\d{3}", r["id"]) and re.fullmatch(r"[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}", r["email"])
        assert r["source"].startswith("https://") and r["type"] in ("college", "ngo", "community") and r["to"] and r["hook"].endswith(".")


def test_emails_sell_nothing_and_offer_a_way_out():
    for m in M:
        t = (m["subject"] + m["body"]).lower()
        assert "{to}" in t and "{hook}" in t and 'reply "no"' in t
        assert not re.search(r"durgapur|asansol|admission|fees|enrol|join our", t)


@pytest.fixture
def root(tmp_path):
    for d in ("promote", "seo", "blog/posts"): shutil.copytree(b.ROOT / d, tmp_path / d)
    (tmp_path / "website").mkdir(); shutil.copy(b.ROOT / "website/sitemap.xml", tmp_path / "website/sitemap.xml"); return tmp_path


def test_save_and_undo(root):
    f = s.save(root, "promote", "r001/guide-rain-alert", "sent", "2027-02-13"); assert json.loads(f.read_text())["r001/guide-rain-alert"] == {"s": "sent", "d": "2027-02-13"}
    s.save(root, "promote", "r001/guide-rain-alert", "undo", "2027-02-13"); assert "r001/guide-rain-alert" not in json.loads(f.read_text())
    assert s.save(root, "indexing", "https://pythonforai.in/blog.html", "requested", "2027-01-01").name == "requests.json"


@pytest.mark.parametrize("a", [("promote", "r999/tools", "sent"), ("promote", "r001/guide-../x", "sent"), ("promote", "r001/tools", "requested"), ("indexing", "https://other.com/", "requested"), ("other", "x", "sent")])
def test_save_refuses_anything_unknown(root, a):
    with pytest.raises(ValueError): s.save(root, *a, "2027-01-01")


def test_growth_data():
    g = b.growth(); assert g["ads"]["on"] in (True, False) and len(g["indexing"]["urls"]) >= 13 and len(g["promote"]["guides"]) >= 4


def test_new_ideas_and_plan_agree():
    pool = json.loads((b.ROOT / "plan/project_pool_additions.json").read_text(encoding="utf-8"))["new_topics"]
    plan = {v["id"]: v for v in json.loads((b.ROOT / "posting/plan.json").read_text(encoding="utf-8"))["longs"]}
    new = [t for t in pool if t.get("rank")]
    assert sorted(t["rank"] for t in new) == list(range(1, len(new) + 1)) and len({t["title"] for t in pool}) == len(pool)
    for t in new:
        if t.get("planned"): assert plan[t["planned"]]["title"] == t["title"] and plan[t["planned"]]["playlist"] == t["playlist"]
    d = json.loads((b.ROOT / "plan/new_ideas_2026-12-26.json").read_text(encoding="utf-8")); assert len(d["new"]) + len(d["already_in_pipeline"]) == d["ideas"] == 90
