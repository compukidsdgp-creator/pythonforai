"""A lesson must never go live before its date, without approval, or in a version the owner has not seen."""
import json, shutil, sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import release as R


@pytest.fixture
def root(tmp_path, monkeypatch):
    real = R.ROOT
    for d in ("learn", "blog", "website"): shutil.copytree(real / d, tmp_path / d)
    for f in ("learn/approved.json", "learn/tested.json"): (tmp_path / f).unlink(missing_ok=True)
    shutil.rmtree(tmp_path / "website/learn", ignore_errors=True); (tmp_path / "website/learn.html").unlink(missing_ok=True)
    f = tmp_path / "website/sitemap.xml"; f.write_text("\n".join(l for l in f.read_text().split("\n") if "/learn" not in l))
    keep = {"for-loops", "variables", "your-first-program-print"}
    for d in (tmp_path / "learn/lessons").iterdir():
        if d.name not in keep: shutil.rmtree(d)
    (tmp_path / "learn/tested.json").write_text(json.dumps({s: R.mark(s, tmp_path) for s in keep}))
    monkeypatch.setattr(R, "ROOT", tmp_path); return tmp_path


FIRST, WEB = "2027-01-04", lambda r: r / "website"


def test_nothing_without_approval(root): assert R.site(WEB(root), "2028-01-01") == ([], []) and not (root / "website/learn").exists()


def test_approved_waits_for_its_date_then_goes_live(root):
    assert R.approve(root, R.batch(R.state(root)[1]), "2026-12-30") == "3 lessons"
    assert R.site(WEB(root), "2027-01-03") == ([], [])
    live, new = R.site(WEB(root), FIRST); assert len(live) == len(new) == 3
    page, hub, known = (root / "website/learn/variables.html").read_text(), (root / "website/learn.html").read_text(), json.loads((root / "website/known.json").read_text())
    assert "your-first-program-print.html" in page and "for-loops.html" in page and "noindex" not in page + hub and "assets/js/ads.js" in page
    assert hub.count('<li data-s="') == 3 and hub.count('class="dc"') == 3 and all(f"learn/{s}.html" in known for s in live) and "learn.html" in known
    x = (root / "website/sitemap.xml").read_text(); assert x.count("/learn/") == 3 and x.count("/learn.html<") == 1
    assert R.site(WEB(root), "2027-01-05")[1] == [] and (root / "website/sitemap.xml").read_text() == x


def test_only_what_the_owner_saw(root):
    seen = R.batch(R.state(root)[1]); f = root / "learn/lessons/variables/lesson.json"; f.write_text(f.read_text().replace("Shopping bill", "Shop bill")); (root / "learn/tested.json").write_text(json.dumps({s: R.mark(s, root) for s in ("for-loops", "variables", "your-first-program-print")}))
    with pytest.raises(ValueError): R.approve(root, seen, "2026-12-30")
    R.approve(root, R.batch(R.state(root)[1]), "2026-12-30"); f.write_text(f.read_text().replace("Shop bill", "Bill"))
    assert "variables" not in R.site(WEB(root), FIRST)[0]


def hide(root, slug):
    """Takes a finished lesson away and gives back a function that puts it there again, as if it was written later."""
    f, keep = root / f"learn/lessons/{slug}/lesson.json", (root / f"learn/lessons/{slug}/lesson.json").read_bytes(); f.unlink()
    return lambda: f.write_bytes(keep)


def test_a_newer_lesson_does_not_stop_the_button_and_is_not_approved(root):
    order = [x["slug"] for x in R.waiting(R.state(root)[1])]; back = hide(root, order[-1]); seen = R.batch(R.state(root)[1]); back()
    assert R.approve(root, seen, "2026-12-30") == "2 lessons (1 newer waiting for you)"
    assert sorted(json.loads((root / "learn/approved.json").read_text())) == sorted(order[:2]) and [x["slug"] for x in R.waiting(R.state(root)[1])] == order[2:]


def test_a_lesson_added_in_front_or_a_made_up_batch_is_refused(root):
    order = [x["slug"] for x in R.waiting(R.state(root)[1])]; back = hide(root, order[0]); seen = R.batch(R.state(root)[1]); back()
    for s in (seen, "0" * 16, "", R.stamp([])):
        with pytest.raises(ValueError): R.approve(root, s, "2026-12-30")
    assert not (root / "learn/approved.json").exists()


def test_a_changed_lesson_with_a_newer_one_behind_it_is_refused(root):
    order = [x["slug"] for x in R.waiting(R.state(root)[1])]; back = hide(root, order[-1]); seen = R.batch(R.state(root)[1]); back()
    f = root / f"learn/lessons/{order[0]}/lesson.json"; f.write_text(f.read_text() + " "); (root / "learn/tested.json").write_text(json.dumps({s: R.mark(s, root) for s in order}))
    with pytest.raises(ValueError): R.approve(root, seen, "2026-12-30")


def test_untested_lesson_waits(root):
    (root / "learn/tested.json").write_text("{}"); assert R.waiting(R.state(root)[1]) == []


def test_plan():
    plan, rows = R.state(); assert len(rows) == 286 == len({x["slug"] for x in rows}); d = [x["date"] for x in rows]; assert d == sorted(d) and d.count(FIRST) == 20
    import datetime; assert {datetime.date.fromisoformat(x).weekday() for x in d if x != FIRST} <= {0, 1, 2, 4, 5}


def test_the_home_page_link_comes_with_the_first_lessons(root):
    f = root / "website/index.html"; old = f.read_text(encoding="utf-8")
    if 'href="learn.html"' in old:                                     # after 4 January 2027 the real page already has it
        assert old.count('href="learn.html"') == 3; return
    R.approve(root, R.batch(R.state(root)[1]), "2026-12-30"); R.site(WEB(root), "2027-01-03"); assert f.read_text(encoding="utf-8") == old
    R.site(WEB(root), FIRST); new = f.read_text(encoding="utf-8"); assert new.count('href="learn.html"') == 3 and 'id="learn-ease"' in new
    assert R.sha(f.read_bytes()) in json.loads((root / "website/known.json").read_text())["index.html"]
    R.site(WEB(root), "2027-01-06"); assert f.read_text(encoding="utf-8") == new
