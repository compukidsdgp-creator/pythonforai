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
