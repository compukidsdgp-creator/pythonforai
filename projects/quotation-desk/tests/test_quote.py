import json, sys, threading
from datetime import date, timedelta
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import pdf
import post
import quote
import shop


@pytest.fixture
def con(tmp_path, monkeypatch):
    monkeypatch.setattr(post, "HERE", tmp_path)
    monkeypatch.setattr(post, "settings", lambda: None)
    c = quote.connect(tmp_path / "shop.db")
    yield c
    c.close()


I = lambda p="Cotton kurta", d="M", q=2: {"product": p, "detail": d, "qty": q}
new = lambda con, items=None, name="Joya Sen", **k: quote.draft(con, name, "joya@example.com", None, "please", items or [I(d="M", q=20), I(d="L", q=25), I(d="XL", q=15)], **k)
sent = lambda con, **k: (q := new(con, **k), quote.send(con, q, lambda d: b"%PDF"))[0]


@pytest.mark.parametrize("t,p", [("490", 49000), ("199.50", 19950), ("199.5", 19950), ("1,500", 150000), ("0.05", 5)])
def test_paise(t, p):
    assert quote.paise(t) == p


@pytest.mark.parametrize("t", ["", "abc", "-5", "1.234", "1e3"])
def test_no_amount(t):
    with pytest.raises(ValueError):
        quote.paise(t)


@pytest.mark.parametrize("p,t", [(0, "₹0"), (49000, "₹490"), (2520000, "₹25,200"), (10000000, "₹1,00,000"), (1234567800, "₹1,23,45,678"), (19950, "₹199.50"), (-5000, "-₹50")])
def test_money(p, t):
    assert quote.money(p) == t


def test_all_sizes_count_together_for_the_price():
    rows, goods, delivery, total = quote.calc([I(d="M", q=20), I(d="L", q=25), I(d="XL", q=15)])
    assert {r["price"] for r in rows} == {42000} and (goods, delivery, total) == (2520000, 0, 2520000)
    assert quote.calc([I(q=4)])[0][0]["price"] == 49000 and quote.calc([I(q=5)])[0][0]["price"] == 45000


def test_delivery_and_discount():
    assert quote.calc([I(q=2)])[2:] == (4000, 102000)
    assert quote.calc([I(q=4)], 50000)[2:] == (4000, 150000)     # after the discount it is below the free limit
    with pytest.raises(ValueError):
        quote.calc([I(q=1)], 49001)
    assert quote.calc([I("T-shirt", "", 50)])[1] == 997500       # 50 × 199.50 without a lost paisa


def test_a_wrong_price_list_names_the_line(tmp_path, monkeypatch):
    f = tmp_path / "p.csv"
    monkeypatch.setattr(quote, "PRICES", f)
    for text, word in (("product,from,price\nA,1,10\nA,x,9\n", "line 3"), ("product,from,price\nA,5,10\n", "from 1 piece"), ("product,from,price\n", "empty")):
        f.write_text(text, encoding="utf-8")
        with pytest.raises(ValueError, match=word):
            quote.price_list()


# ---- what the AI read against the words of the customer
def test_check_finds_what_does_not_fit():
    text = "60 kurtas: 20 M, 25 L, 15 XL before 12 March"
    good = {"items": [I(d="M", q=20), I(d="L", q=25), I(d="XL", q=15)], "needed_by": "before 12 March"}
    assert quote.check(good, text) == (good["items"], "before 12 March", [])
    items, when, bad = quote.check({"items": [I(d="M", q=20), I(d="L", q=25)], "needed_by": "in March 2027"}, text)
    assert when == "" and any("60" in b for b in bad) and any("15" in b for b in bad) and any("March 2027" in b for b in bad)
    assert quote.check({"items": [I(q=12)], "needed_by": ""}, "a dozen kurtas")[2] == [] == quote.check({"items": [I(q=1), I(q=1)], "needed_by": ""}, "one red and one green")[2]
    assert "24" in quote.check({"items": [I(q=24)], "needed_by": ""}, "do darjan kurte")[2][0]
    items, _, bad = quote.check({"items": [I("other", "ties", 30), I(q=0)], "needed_by": ""}, "30 ties and kurtas")
    assert items == [] and "price list" in bad[0] and "How many" in bad[1]


def test_the_mistake_of_our_first_test_is_found_now():
    x = next(x for x in json.loads((ROOT / "tests/first_run.json").read_text(encoding="utf-8"))["rows"] if x["text"].startswith("Can you make 100"))
    assert x["warnings"] == [] and sum(i["qty"] for i in x["ai"]["items"]) == 200
    _, _, bad = quote.check(x["ai"], x["text"])
    assert "Counted twice?" in bad[0] and "200 pieces" in bad[0] and "logo" in bad[1]
    assert quote.check({"items": [I(q=10), I(q=10)], "needed_by": ""}, "10 M and 10 L")[2] == []
    second = quote.check({"items": [I("T-shirt", "", 100), I("T-shirt", "", 50)], "needed_by": ""}, "100 T-shirts: 50 M, 50 L")[2]
    assert second == ["The number 50 stands 2 times in the message, but 1 time(s) in the table."]
    assert quote.check({"items": [I("other", "saree", 3), I("Dupatta", "", 2)], "needed_by": ""}, "3 sarees, 2 dupattas")[2] == ["Not in the price list: saree. Answer this wish yourself."]


# ---- the way to the order
def test_the_whole_way(con):
    q = new(con, when="before 12 March")
    assert quote.get(con, q)["number"] == f"Q-{date.today().year}-001" and not (post.HERE / "outbox").exists()
    assert quote.send(con, q, pdf.make) == ""
    names = sorted(f.suffix for f in (post.HERE / "outbox").iterdir())
    assert names == [".eml", ".pdf"]
    o, fresh = quote.accept(con, q, "by email")
    assert fresh and quote.accept(con, q, "by email") == (o, False)
    x = quote.orders(con)[0]
    assert (x["total"], x["what"], x["needed_by"], x["status"]) == (2520000, "60 × Cotton kurta", "before 12 March", "new")
    for to in quote.STEPS[1:]:
        quote.step(con, o, to)
    assert [r["status"] for r in con.execute("SELECT status FROM order_steps ORDER BY id")] == list(quote.STEPS)


def test_a_new_price_list_does_not_change_a_sent_quotation(con, tmp_path, monkeypatch):
    q, d = sent(con), new(con)
    f = tmp_path / "p.csv"
    f.write_text(quote.PRICES.read_text(encoding="utf-8").replace("50,420", "50,460"), encoding="utf-8")
    monkeypatch.setattr(quote, "PRICES", f)
    assert quote.get(con, q)["total"] == 2520000 and quote.get(con, d)["total"] == 2760000
    o, _ = quote.accept(con, q, "x")
    assert con.execute("SELECT total, (SELECT sum(amount) FROM order_items WHERE order_id = orders.id) FROM orders").fetchone()[:] == (2520000, 2520000)


def test_a_sent_quotation_cannot_be_changed_only_replaced(con):
    q = sent(con)
    with pytest.raises(ValueError):
        quote.change(con, q, [I()], "", 0)
    assert "Only a draft" in quote.send(con, q, lambda d: b"")
    n = quote.new_version(con, q)
    assert quote.get(con, n)["number"].endswith("-001-2") and len(quote.get(con, n)["rows"]) == 3
    with pytest.raises(ValueError):
        quote.accept(con, q, "x")                              # the old one is not valid any more
    quote.send(con, n, lambda d: b"")
    assert quote.get(con, quote.new_version(con, n))["number"].endswith("-001-3")
    assert quote.get(con, new(con))["number"].endswith("-002")


def test_too_late(con):
    q = sent(con)
    with pytest.raises(ValueError, match="valid until"):
        quote.accept(con, q, "x", today=date.today() + timedelta(days=11))
    assert quote.accept(con, q, "x", today=date.today() + timedelta(days=10))[1]


def test_a_draft_is_no_order(con):
    with pytest.raises(ValueError):
        quote.accept(con, new(con), "x")


def test_mail_server_says_no(con):
    def broken(*a): raise OSError()
    q = new(con)
    assert "Not sent" in quote.send(con, q, lambda d: b"", broken) and quote.get(con, q)["status"] == "draft"
    assert quote.send(con, q, lambda d: b"") == ""


def test_two_clicks_at_the_same_moment(con, tmp_path):
    q, out = sent(con), []
    def click():
        c = quote.connect(tmp_path / "shop.db")
        out.append(quote.accept(c, q, "x"))
        c.close()
    t = [threading.Thread(target=click) for _ in range(8)]
    [x.start() for x in t], [x.join() for x in t]
    assert len({o for o, _ in out}) == 1 and sum(n for _, n in out) == 1 and con.execute("SELECT count(*) FROM orders").fetchone()[0] == 1


def test_steps_of_an_order(con):
    o, _ = quote.accept(con, sent(con), "x")
    for wrong in ("ready", "delivered", "new"):
        with pytest.raises(ValueError):
            quote.step(con, o, wrong)
    quote.step(con, o, "cancelled")
    with pytest.raises(ValueError):
        quote.step(con, o, "in work")


def test_the_pdf_shows_hindi_and_rupees(con):
    import pypdfium2
    q = quote.draft(con, "जोया सेन", "joya@example.com", None, "x", [I(d="नीला, M", q=60)], "12 March")
    t = pypdfium2.PdfDocument(pdf.make(quote.get(con, q)))[0].get_textpage().get_text_range()
    assert "₹25,200" in t and "Quotation Q-" in t and "Valid until" in t and "free" in t
    many = quote.draft(con, "A B", "a@example.com", None, "x", [I(d=str(i), q=1) for i in range(60)])
    assert len(pypdfium2.PdfDocument(pdf.make(quote.get(con, many)))) > 1


def test_the_ai_cannot_write_a_price(monkeypatch):
    sent = {}
    class R:
        raise_for_status = lambda s: None
        json = lambda s: {"message": {"content": '{"items": [], "needed_by": ""}'}}
    monkeypatch.setattr(quote.requests, "post", lambda *a, json, **k: sent.update(json) or R())
    quote.ask("hello", ["A"])
    assert "price" not in json.dumps(sent["format"]) and "490" not in json.dumps(sent)


def test_real_run_file():
    f = ROOT / "tests/real_run.json"
    if f.exists():
        for x in json.loads(f.read_text(encoding="utf-8"))["rows"]:
            assert quote.check(x["ai"], x["text"])[2] == x["warnings"]
