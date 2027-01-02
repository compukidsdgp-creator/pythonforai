"""Runs the step files like the student does, makes the usual mistakes, and clicks through the page."""
import io
import json
import shutil
import sys
from pathlib import Path

import pytest

import ai
import check_me
import orders
import paper

HERE = Path(__file__).resolve().parents[1]
STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in (HERE / "steps").glob("step*.py")}
right = lambda r: [ok for _, ok, _ in r]
first = lambda r: next(h for _, ok, h in r if not ok)


def box(tmp_path, code):
    (tmp_path / "my_quote.py").write_text(code, encoding="utf-8")
    return check_me.results(tmp_path)


def test_every_step_brings_more(tmp_path):
    for n, w in {"1": 1, "2": 2, "3": 4, "4": 6, "5": 7}.items():
        want = [i < w for i in range(7)] if n != "2" else [True, True, False, True, False, False, False]
        assert right(box(tmp_path, STEP[n])) == want, n


@pytest.mark.parametrize("a, b, words", [
    ("import re\n", "", "name 're' is not defined"), ("from prices import PRICES\n", "", "name 'PRICES' is not defined"), (">= start", "<= start", "pieces >= start"), ("price(product, together)", "price(product, pieces)", "priced alone"),
    (" if p == product", "", "if p == product"), ("if n not in said", "", "gives a warning"), ("said.count(n) > read.count(n)", "n not in read", "wrote 50 twice"), (" and n != total", "", "n != total"), ("in set(said)", "in said", "set(said)"), ("def quote(items):", "def quote(items)", "SyntaxError"), ("    return each\n", "", "first price")])
def test_the_hint_names_the_mistake(tmp_path, a, b, words):
    assert a in STEP["4"]
    r = box(tmp_path, STEP["4"].replace(a, b, 1))
    assert not all(right(r)[:6]) and words in first(r), r


def test_the_sums_of_the_video(tmp_path, capsys):
    for n, want in (("1", "420"), ("2", "27000"), ("3", "25200")):
        exec(STEP[n], {"__name__": "x"})
        assert want in capsys.readouterr().out


def test_paper():
    assert [paper.rupees(n) for n in (40, 999, 1000, 25200, 125000, 12345678)] == ["₹40", "₹999", "₹1,000", "₹25,200", "₹1,25,000", "₹1,23,45,678"]
    from pypdf import PdfReader
    t = PdfReader(io.BytesIO(paper.make("ज़ोया Khan", [["kurta", "M", 20, 420, 8400], ["kurta", "L", 40, 420, 16800]], 25200))).pages[0].extract_text()
    assert "₹25,200" in t and "₹16,800" in t and "Khan" in t


def test_orders_keep_the_price(tmp_path, monkeypatch):
    monkeypatch.setattr(orders, "FILE", tmp_path / "o.db")
    orders.add("Zoya", [["kurta", "M", 20, 420, 8400]], 8400)
    for want in ("in work", "ready", "delivered", "delivered"):
        orders.forward(1)
        assert orders.every() == [(1, "Zoya", "20 kurta M", 8400, want)]


def test_read(monkeypatch):
    class R:
        status_code = 200
        raise_for_status = staticmethod(lambda: None)
        json = staticmethod(lambda: {"message": {"content": json.dumps({"lines": [{"product": "kurta", "size": "M", "pieces": 20}, {"product": "other", "size": "caps", "pieces": 5}]})}})
    monkeypatch.setattr(ai.requests, "post", lambda *a, **k: R)
    assert ai.read("x") == [["kurta", "M", 20]] and ai.other == ["caps"]


def test_the_page(tmp_path, monkeypatch):
    from streamlit.testing.v1 import AppTest
    for f in ("page.py", "ai.py", "orders.py", "paper.py", "prices.py"):
        shutil.copy(HERE / f, tmp_path)
    shutil.copytree(HERE / "fonts", tmp_path / "fonts")
    (tmp_path / "my_quote.py").write_text(STEP["4"], encoding="utf-8")
    for m in ("ai", "my_quote", "orders", "paper", "prices"):
        sys.modules.pop(m, None)
    sys.path.insert(0, str(tmp_path))
    try:
        import ai as mine
        mine.read = lambda text: [["t-shirt", "M", 100], ["t-shirt", "L", 50]] if "100" in text else [["kurta", "M", 20], ["kurta", "L", 40]]
        t = AppTest.from_file(str(tmp_path / "page.py"), default_timeout=60).run()
        assert not t.exception
        t.text_input[0].input("Zoya")
        t.text_area[0].input("60 kurte, 20 M aur 40 L")
        t.button[0].click().run()
        assert not t.exception and not t.error and t.header[0].value == "Total ₹25,200"
        next(b for b in t.button if "yes" in b.label).click().run()
        assert not t.exception and "Zoya" in t.markdown[-1].value and "₹25,200" in t.markdown[-1].value and not t.header
        t.text_area[0].input("Need 100 T-shirts, 50 M, 50 L, before Friday")
        t.button[0].click().run()
        assert t.error[0].value == "50 is not in the table" and t.header[0].value == "Total ₹30,000"
    finally:
        sys.path.remove(str(tmp_path))
        for m in ("ai", "my_quote", "orders", "paper", "prices"):
            sys.modules.pop(m, None)
