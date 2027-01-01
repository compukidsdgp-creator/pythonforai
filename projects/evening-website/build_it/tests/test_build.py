"""Every step file, the checker and the small server."""
import shutil
import sys
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import check_me  # noqa: E402
import serve  # noqa: E402

STEP = {p.stem[4]: p for p in sorted((HERE / "steps").glob("step*.html"), reverse=True)}


@pytest.fixture
def site(tmp_path):
    s = tmp_path / "my_site"
    shutil.copytree(HERE / "my_site", s, ignore=shutil.ignore_patterns("*.html"))
    return s


def put(site, n):
    (site / "index.html").write_text(STEP[n].read_text(encoding="utf-8"), encoding="utf-8")
    if n == "7":
        shutil.copy(HERE / "steps/step7_contact.html", site / "contact.html")


right = lambda site: [bool(r) for _, r, _ in check_me.results(site)]


@pytest.mark.parametrize("n,want", [("1", "1000110"), ("2", "1100110"), ("3", "1110110"), ("4", "1111110"), ("5", "1111010"), ("6", "1111110"), ("7", "1111111")])
def test_steps(site, n, want):
    put(site, n)
    assert "".join(str(int(x)) for x in right(site)) == want


def test_nothing_there(site):
    assert not any(right(site))
    (site / "Index.html").write_text("<title>A</title><h1>A</h1>")
    assert not right(site)[0] and "not Index.html" in check_me.results(site)[0][2]


def test_the_hint_names_the_real_file(site):
    put(site, "5")
    assert "The file is called Radio.JPG" in check_me.results(site)[4][2]


@pytest.mark.parametrize("bad", ["Call me: 98765 43210", "[Your Name]", "Born on 3 May", "Born 12 May 2008", "987 654 3210", "+91-987-654-3210", "९८७६५ ४३२१०", "<!-- 9876543210 -->", "ghp_" + "a1" * 12, '<a href="tel:123">x</a>'])
def test_private(site, bad):
    put(site, "6")
    f = site / "index.html"
    f.write_text(f.read_text(encoding="utf-8").replace("<p>My grandfather", f"<p>{bad} My grandfather"), encoding="utf-8")
    assert not right(site)[5]


@pytest.mark.parametrize("link", ["C:\\Users\\a\\Radio.JPG", "file:///C:/Radio.JPG", "/Radio.JPG", "missing.png"])
def test_wrong_links(site, link):
    put(site, "6")
    f = site / "index.html"
    f.write_text(f.read_text(encoding="utf-8").replace("Radio.JPG", link), encoding="utf-8")
    assert not right(site)[4]


@pytest.mark.parametrize("fine", ["A birthday reminder in Python", "My project 1", "In 2026 we had 1234 visitors", '<a href="https://github.com/">GitHub</a>'])
def test_no_false_alarm(site, fine):
    put(site, "6")
    f = site / "index.html"
    f.write_text(f.read_text(encoding="utf-8").replace("My grandfather left", f"{fine} My grandfather left"), encoding="utf-8")
    assert all(right(site)[:6])


@pytest.mark.parametrize("old,new", [("</section>", ""), ("</script>", ""), ("</h1>", ""), ("</h2>", ""), ('src="dial.js"', 'src="radio.css"'), ('href="radio.css"', 'href="dial.js"'), ("Radio.JPG", "http://[x")])
def test_usual_mistakes_are_never_ready(site, old, new):
    put(site, "7")
    f = site / "index.html"
    f.write_text(f.read_text(encoding="utf-8").replace(old, new, 1), encoding="utf-8")
    assert check_me.main(site) == 1


def test_private_number_is_never_ready_even_with_two_pages(site, capsys):
    put(site, "7")
    (site / "contact.html").write_text((site / "contact.html").read_text(encoding="utf-8").replace("Which radio", "98765 43210 Which radio"), encoding="utf-8")
    (site / "folder.html").mkdir()
    assert check_me.main(site) == 1 and "Ready" not in capsys.readouterr().out


def test_links_in_css_and_dot_slash(site):
    put(site, "7")
    for n in ("index.html", "contact.html"):
        (site / n).write_text((site / n).read_text(encoding="utf-8").replace('href="contact', 'href="./contact').replace('href="index', 'href="./index'), encoding="utf-8")
    assert all(right(site))
    (site / "radio.css").write_text((site / "radio.css").read_text(encoding="utf-8").replace("jost.woff2", "Jost.woff2"), encoding="utf-8")
    assert not right(site)[4]


def test_script_above_the_sections(site):
    t = STEP["6"].read_text(encoding="utf-8").replace('<script src="dial.js"></script>\n', "").replace("<h1>", '<script src="dial.js"></script>\n<h1>')
    (site / "index.html").write_text(t, encoding="utf-8")
    assert not right(site)[3]


def test_own_look_and_hindi(site):
    shutil.copy(site / "radio.css", site / "mine.css")
    (site / "index.html").write_text(STEP["6"].read_text(encoding="utf-8").replace("radio.css", "mine.css").replace("Rain log", "बारिश की डायरी"), encoding="utf-8")
    assert all(right(site)[:6])


def test_server(site, monkeypatch, capsys):
    put(site, "5")
    (site / ".secret").write_text("x")
    monkeypatch.setattr(serve, "SITE", site)
    s = ThreadingHTTPServer(("127.0.0.1", 0), serve.Like_GitHub)
    threading.Thread(target=s.serve_forever, daemon=True).start()

    def get(p):
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{s.server_port}/{p}") as r:
                return r.status, r.headers["Content-Type"]
        except urllib.error.HTTPError as e:
            return e.code, ""
    assert get("") == (200, "text/html") and get("Radio.JPG")[0] == 200 and get("dial.js")[0] == 200
    assert [get(x)[0] for x in ("radio.jpg", ".secret", "../serve.py", "%2e%2e/serve.py", "%2e%2e%5cserve.py", "nothing")] == [404] * 6
    assert "The file is called Radio.JPG" in capsys.readouterr().out
    s.shutdown()


def test_every_step_works_in_a_small_kit():
    assert sum(1 for x in STEP["6"].read_text(encoding="utf-8").splitlines() if x.strip()) == 18
    assert sum(f.stat().st_size for f in (HERE / "my_site").iterdir()) < 120_000
