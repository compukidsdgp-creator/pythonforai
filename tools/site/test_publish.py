import ftplib, importlib.util
from pathlib import Path
import pytest
spec = importlib.util.spec_from_file_location("pfa_publish", Path(__file__).with_name("publish.py")); p = importlib.util.module_from_spec(spec); spec.loader.exec_module(p)


class FTP:
    def __init__(s, files, bad=None): s.files, s.bad = dict(files), bad
    def retrbinary(s, c, w):
        if c[5:] not in s.files: raise ftplib.error_perm("550")
        w(s.files[c[5:]])
    def storbinary(s, c, b):
        n, d = c[5:], b.read()
        if n == s.bad: s.bad = None; s.files[n] = d[:3]; raise ftplib.error_temp("cut")
        s.files[n] = d


@pytest.fixture
def web(tmp_path):
    for n, t in {"a.css": b"new css", "i.html": b"<p>new page</p></body>"}.items(): (tmp_path / n).write_bytes(t)
    return tmp_path


OLD = {"a.css": b"old css", "i.html": b"<p>old</p></body>", "owner.txt": b"mine"}
KNOWN = {n: [p.sha(OLD[n])] for n in ("a.css", "i.html")}


def test_uploads_styles_first_and_leaves_other_files(web):
    f = FTP(OLD); t = p.plan(f, web, KNOWN); assert [x[0] for x in t] == ["a.css", "i.html"]
    p.publish(f, t, lambda: f, lambda n, b: True); assert f.files["i.html"].startswith(b"<p>new") and f.files["owner.txt"] == b"mine" and p.plan(f, web, KNOWN) == []


def test_owner_edit_stops_everything(web):
    f = FTP(dict(OLD, **{"i.html": b"owner edit"}))
    with pytest.raises(p.site.SiteError, match="i.html"): p.plan(f, web, KNOWN)
    assert f.files["a.css"] == b"old css"


@pytest.mark.parametrize("bad,check", [("i.html", True), (None, False)])
def test_any_failure_puts_the_old_files_back(web, bad, check):
    f = FTP(OLD, bad)
    with pytest.raises(p.site.SiteError, match="put back"): p.publish(f, p.plan(f, web, KNOWN), lambda: f, lambda n, b: check)
    assert f.files == OLD


def test_visitor_check():
    def fake(u): return b"<p>new page</p><script>added by host</script></body>"
    assert p.opens("i.html", b"<p>new page</p></body>", fake)
    def fake(u): return b"error"
    assert not p.opens("i.html", b"<p>new page</p></body>", fake)


def test_new_file_is_added_and_a_failure_still_restores_the_rest(web):
    (web / "logo.svg").write_bytes(b"<svg/>"); known = dict(KNOWN, **{"logo.svg": []})
    f = FTP(OLD); p.publish(f, p.plan(f, web, known), lambda: f, lambda n, b: True); assert f.files["logo.svg"] == b"<svg/>"
    f = FTP(OLD, "i.html")
    with pytest.raises(p.site.SiteError): p.publish(f, p.plan(f, web, known), lambda: f, lambda n, b: True)
    assert {k: f.files[k] for k in OLD} == OLD
