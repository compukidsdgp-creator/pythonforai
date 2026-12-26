import json, re
import pytest
import build_blog as b

P = b.load()["rain-alert"]
YT = {"id": P["video"], "kind": "long", "platform": "youtube", "status": "posted", "url": "https://youtu.be/abcdefghijk", "date": "2027-02-12"}


def test_nothing_goes_live_without_approval_and_a_public_video():
    ok = {P["video"]: "2026-12-26"}
    assert b.ready({"rain-alert": P}, {"approved": ok, "posts": []}) == []
    assert b.ready({"rain-alert": P}, {"approved": {}, "posts": [YT]}) == []
    assert b.ready({"rain-alert": P}, {"approved": ok, "posts": [dict(YT, status="scheduled")]}) == []
    assert b.ready({"rain-alert": P}, {"approved": ok, "posts": [YT]})[0][2] == {"id": "abcdefghijk", "date": "2027-02-12"}


def test_live_page_is_indexable_and_sample_is_not():
    a = lambda n, d: "assets/" + n
    live, sample = (b.page("rain-alert", P, y, a, []) for y in ({"id": "abcdefghijk", "date": "2027-02-12"}, None))
    assert "noindex" not in live and '"VideoObject"' in live and 'YT="abcdefghijk"' in live
    assert "noindex" in sample and "VideoObject" not in sample and '<section id="more">' not in live
    assert "${{ secrets.BOT_TOKEN }}" in re.sub(r"<[^>]+>", "", live)
    for t in re.findall(r'<script type="application/ld\+json">(.*?)</script>', live): json.loads(t)


def test_highlight_fails_loudly_if_the_code_changed():
    with pytest.raises(ValueError): b.lines("a\nb", "zzz", None)


def test_cards_change_only_their_own_place():
    h = "<h1>Keep</h1><!-- PFA:blog -->old<!-- /PFA:blog --><footer>Keep</footer>"
    x = b.inject(h, "blog", "NEW"); assert x == b.inject(x, "blog", "NEW") and "old" not in x and x.startswith("<h1>Keep</h1>") and x.endswith("<footer>Keep</footer>")
    with pytest.raises(ValueError): b.inject("<h1>no marks</h1>", "blog", "NEW")


def test_search_and_accessibility_details_on_every_live_guide():
    a = lambda n, d: "assets/" + n
    posts = b.load()
    for slug, p in posts.items():
        h = b.page(slug, p, {"id": "abcdefghijk", "date": "2027-02-12"}, a, [x for x in posts.items() if x[0] != slug])
        art = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S).group(1))[0]
        assert art["datePublished"] == art["dateModified"] == "2027-02-12" and art["mainEntityOfPage"]["@id"] == art["url"]
        assert (b.ROOT / "website/logo.png").exists() and art["publisher"]["logo"]["url"] == "https://pythonforai.in/logo.png"
        assert 'og:site_name" content="Python for AI"' in h and 'rel="preload" href="assets/inter.woff2"' in h and "noindex" not in h
        assert p["thumb_alt"] and h.count(b.esc(p["thumb_alt"])) == 2
        for i in range(len(p["files"])): assert f'id="tab-{i}" aria-controls="pane-{i}"' in h and f'id="pane-{i}" role="tabpanel"' in h
    old = b.page("rain-alert", dict(P, updated="2027-03-01"), {"id": "abcdefghijk", "date": "2027-02-12"}, a, [])
    assert '"dateModified": "2027-03-01"' in old


def test_sample_has_no_font_preload():
    assert 'rel="preload"' not in b.page("rain-alert", P, None, lambda n, d: "data:x", [])
