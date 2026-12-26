import importlib.util, json, shutil
from pathlib import Path
import pytest
H = Path(__file__).parent
def mod(n): s = importlib.util.spec_from_file_location("pfa_" + n, H / f"{n}.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
ch, pub = mod("channel"), mod("publish")
P = ch.blog.load()["rain-alert"]; OLD = Path(H.parents[1] / "website")
YT = {"id": P["video"], "kind": "long", "platform": "youtube", "status": "posted", "url": "https://youtu.be/abcdefghijk", "date": "2027-02-12"}
OK = {"approved": {P["video"]: "x"}, "posts": [YT]}


@pytest.fixture
def web(tmp_path): shutil.copytree(OLD, tmp_path / "w"); return tmp_path / "w"


def snap(w): return {str(f.relative_to(w)): f.read_bytes() for f in w.rglob("*") if f.is_file()}


@pytest.mark.parametrize("ledger,public", [({"approved": {}, "posts": [YT]}, True), ({"approved": {P["video"]: "x"}, "posts": []}, True), (OK, False)])
def test_nothing_changes_until_approved_posted_and_public(web, ledger, public):
    a = snap(web); assert ch.apply(web, {"rain-alert": P}, ledger, lambda v: public) == ([], []) and snap(web) == a


def test_post_appears_in_all_places_and_nothing_else_changes(web):
    a = snap(web); live, new = ch.apply(web, {"rain-alert": P}, OK, lambda v: True); b = snap(web)
    assert new == ["rain-alert"]
    changed = {n for n in a if a[n] != b[n]}
    assert changed == {"portfolio.html", "index.html", "assets/data/blogs.json", "sitemap.xml", "known.json"}
    for n in ("portfolio.html", "index.html"):
        cut = lambda s: s[:s.index(b"<!-- PFA:project -->")] + s[s.index(b"<!-- /PFA:project -->"):]
        same = cut(a[n]).replace(ch.BUTTON.encode(), b'<a href="tutorials.html" class="btn-o">')      # only the tutorials button may differ
        assert same == cut(b[n]) and b"blog/rain-alert.html" in b[n]
    posts = json.loads(b["assets/data/blogs.json"]); assert [x["slug"] for x in posts][0] == "rain-alert" and posts[1:] == json.loads(a["assets/data/blogs.json"])
    assert b"noindex" not in b["blog/rain-alert.html"] and b"/blog/rain-alert.html<" in b["sitemap.xml"]
    known = json.loads(b["known.json"]); assert all(pub.sha(v) in known[n] for n, v in b.items() if n in known) and set(n for n in b if n.startswith("blog/")) <= set(known)
    assert ch.apply(web, {"rain-alert": P}, OK, lambda v: False)[1] == [] and snap(web) == b      # a second run changes nothing, and a YouTube hiccup removes nothing


def test_new_posts_upload_before_the_lists_that_link_to_them():
    n = ["assets/data/blogs.json", "blog/x.html", "index.html", "blog/assets/x.webp", "sitemap.xml"]
    o = sorted(n, key=pub.order); assert o[:2] == ["blog/assets/x.webp", "blog/x.html"]


def test_tutorials_page_and_home_button(web):
    assert not (web / "tutorials.html").exists() and (web / "index.html").read_text().count(ch.BUTTON) == 1
    ch.apply(web, {"rain-alert": P}, OK, lambda v: True); t = (web / "tutorials.html").read_text()
    assert "https://youtu.be/abcdefghijk" in t and "blog/rain-alert.html" in t and t.count('"soon": 1') == 3 and "%" + "V%" not in t and "noindex" not in t
    assert ch.BUTTON not in (web / "index.html").read_text() and "/tutorials.html<" in (web / "sitemap.xml").read_text()
    assert pub.order("tutorials.html") < pub.order("index.html")
