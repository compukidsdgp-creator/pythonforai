import csv, io, json, subprocess, sys, threading
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tests")]
import invoice
import paisa_run
import pdf
import post
import shop

HOME, D = "West Bengal", date(2026, 12, 30)


@pytest.fixture
def con(tmp_path, monkeypatch):
    monkeypatch.setattr(post, "HERE", tmp_path)
    monkeypatch.setattr(post, "settings", lambda: None)
    c = invoice.connect(tmp_path / "shop.db")
    yield c
    c.close()


def order(con, rows=(("Cotton kurta", "M", 60, "420"),), name="Joya Sen", discount=0, delivery=0, no=[0]):
    no[0] += 1
    total = sum(q * invoice.paise(p) for _, _, q, p in rows) - discount + delivery
    with con:
        who = shop.customer(con, name, None, f"{name.split()[0].lower()}@example.com")
        o = con.execute("INSERT INTO orders (number, customer_id, needed_by, delivery, discount, total, created) VALUES (?, ?, '', ?, ?, ?, ?)", (f"O-{no[0]}", who, delivery, discount, total, shop.now())).lastrowid
        con.executemany("INSERT INTO order_items (order_id, product, detail, qty, price, amount) VALUES (?, ?, ?, ?, ?, ?)", [(o, a, b, q, invoice.paise(p), q * invoice.paise(p)) for a, b, q, p in rows])
    return o


made = lambda con, o, state=HOME, **k: invoice.get(con, invoice.make(con, o, state, today=k.pop("today", D), **k)[0])


# ---- tax
def test_same_state_two_halves_other_state_one(con):
    a, b = made(con, order(con)), made(con, order(con), "Jharkhand")
    assert (a["taxable"], a["cgst"], a["sgst"], a["igst"], a["total"]) == (2520000, 63000, 63000, 0, 2646000)
    assert (b["cgst"], b["sgst"], b["igst"], b["total"]) == (0, 0, 126000, 2646000)


def test_ravi_and_the_two_paise(con):
    d = made(con, order(con, [("T-shirt", "M", 50, "199.50"), ("T-shirt", "L", 50, "199.50")]))
    assert (d["cgst"], d["sgst"], d["total"]) == (49875, 49875, 2094750)
    run = json.loads((ROOT / "tests/paisa_run.json").read_text())
    assert run["ravi"] == [20947.52, 20947.5] == list(paisa_run.usual([(50, 199.5), (50, 199.5)])) and run["whole_paise_does_not_add_up"] == 0 and run["by_paise"] == {"1": 2382, "2": 166, "3": 8} and run["usual_way_does_not_add_up"] == 2556


def test_an_expensive_piece_takes_the_other_rate_after_the_discount(con):
    d = made(con, order(con, [("Cotton kurta", "silk", 1, "2600"), ("Dupatta", "", 1, "180")]))
    assert [r["rate"] for r in d["rows"]] == [1800, 500] and d["total"] == 278000 + 2 * 23400 + 2 * 450
    assert made(con, order(con, [("Cotton kurta", "silk", 1, "2600")], discount=10000))["rows"][0]["rate"] == 500


def test_discount_and_delivery_are_all_shared_out(con):
    d = made(con, order(con, [("Dupatta", "", 1, "180"), ("T-shirt", "", 1, "250"), ("School shirt", "", 1, "320")], discount=10001, delivery=4000))
    assert sum(r["discount"] for r in d["rows"]) == 10001 and d["taxable"] == 75000 - 10001 + 4000 and d["rows"][-1]["hsn"] == "6205" and d["rows"][-1]["rate"] == 500
    with pytest.raises(ValueError, match="two rates"):
        invoice.make(con, order(con, [("Cotton kurta", "silk", 1, "2600"), ("Dupatta", "", 1, "180")], delivery=100), HOME, today=D)
    for off in (18000, 18001):
        with pytest.raises(ValueError, match="discount"):
            invoice.make(con, order(con, [("Dupatta", "", 1, "180")], discount=off), HOME, today=D)


# ---- three kinds of shops
def test_a_shop_without_gst_number_writes_no_tax(con, monkeypatch):
    monkeypatch.setitem(invoice.C, "gst", "no")
    d = made(con, order(con, [("Anything", "", 1, "100")]))
    with pytest.raises(ValueError, match="another state"):
        invoice.make(con, order(con), "Bihar")
    assert (d["kind"], d["cgst"], d["total"]) == ("no", 0, 10000)
    t = text(pdf.make(d))
    assert "BILL" in t and "TAX INVOICE" not in t and "GSTIN" not in t and "CGST" not in t


def test_composition(con, monkeypatch):
    monkeypatch.setitem(invoice.C, "gst", "composition")
    d = made(con, order(con))
    assert d["total"] == 2520000 and "not eligible to collect tax" in text(pdf.make(d)) and "BILL OF SUPPLY" in text(pdf.make(d)) and "6211" in text(pdf.make(d)) and "CGST" not in text(pdf.make(d))
    with pytest.raises(ValueError, match="another state"):
        invoice.make(con, order(con), "Bihar")


# ---- GST number
def test_gst_number():
    assert invoice.gstin("27aapfu0939f1zv ") == "27AAPFU0939F1ZV" and invoice.gstin("") == "" and invoice.gstin(invoice.C["gstin"])
    for wrong in ("27AAPFU0939F1ZW", "27AAPFU0993F1ZV", "99AAPFU0939F1ZV", "27AAPFU0939F1Z", "hello"):
        with pytest.raises(ValueError):
            invoice.gstin(wrong)


def test_a_buyer_with_a_number_needs_an_address(con):
    o = order(con)
    with pytest.raises(ValueError, match="address"):
        invoice.make(con, o, "Jharkhand", "", "20BBBBB0000B1Z7")
    assert made(con, o, "Jharkhand", address="5 Test Street, Ranchi", buyer_gstin="20BBBBB0000B1Z7")["gstin"] == "20BBBBB0000B1Z7"
    assert "50,000" in invoice.problems(HOME, "", "", [{"taxable": 5000000}])[0] and not invoice.problems(HOME, "", "", [{"taxable": 4999999}])


# ---- numbers
def test_the_number_starts_again_in_april(con):
    n = lambda y, m, d: made(con, order(con), today=date(y, m, d))["number"]
    assert [n(2026, 12, 30), n(2027, 3, 31), n(2027, 4, 1), n(2027, 4, 2)] == ["INV/26-27/001", "INV/26-27/002", "INV/27-28/001", "INV/27-28/002"]
    with pytest.raises(ValueError, match="date of this computer"):
        n(2027, 1, 1)
    with pytest.raises(ValueError, match="16"):
        invoice.number(con, "invoices", "MY-LONG-SHOP", D)


def test_a_failure_leaves_no_gap(con):
    made(con, order(con))
    with pytest.raises(ValueError, match="items.csv"):
        invoice.make(con, order(con, [("Saree", "", 1, "900")]), HOME, today=D)
    assert made(con, order(con))["number"] == "INV/26-27/002"


def test_ten_clicks_at_the_same_moment(con, tmp_path):
    o, out = order(con), []
    def click():
        k = invoice.connect(tmp_path / "shop.db"); out.append(invoice.make(k, o, HOME, today=D)); k.close()
    t = [threading.Thread(target=click) for _ in range(10)]
    [x.start() for x in t]; [x.join() for x in t]
    assert len({i for i, _ in out}) == 1 and sum(new for _, new in out) == 1


def test_a_new_rate_does_not_change_an_old_invoice(con, tmp_path, monkeypatch):
    o = order(con); d = made(con, o)
    f = tmp_path / "items.csv"; f.write_text("product,hsn,rate,above,rate_above\nCotton kurta,6211,12,,\n", encoding="utf-8")
    monkeypatch.setattr(invoice, "ITEMS", f)
    assert invoice.get(con, d["id"]) == d and pdf.make(d)
    assert made(con, order(con))["total"] == 2822400


def test_cancel_keeps_the_number(con):
    o = order(con); a = made(con, o)
    with pytest.raises(ValueError):
        invoice.cancel(con, a["id"], "")
    assert not invoice.waiting(con)
    invoice.cancel(con, a["id"], "Wrong state")
    assert len(invoice.waiting(con)) == 1 and made(con, o, "Bihar")["number"] == "INV/26-27/002"
    assert "CANCELLED: Wrong state" in text(pdf.make(invoice.get(con, a["id"])))
    rows = list(csv.DictReader(io.StringIO(invoice.month_csv(con, "2026-12").lstrip("\ufeff"))))
    assert [r["status"] for r in rows] == ["cancelled", "open"] and rows[1]["total"] == "26460.00" and rows[1]["taxable by HSN and rate"] == "6211 at 5.0%: 25200.00" and [r["reason"] for r in rows] == ["Wrong state", ""]


# ---- money
def test_two_payments_two_receipts(con):
    d = made(con, order(con))
    p = invoice.pay(con, d["id"], 1323000, "UPI", "4471", D)
    with pytest.raises(ValueError, match="already written down"):
        invoice.pay(con, d["id"], 100, "UPI", "4471", D)
    with pytest.raises(ValueError, match="13,230"):
        invoice.pay(con, d["id"], 1323001, "Cash", "", D)
    with pytest.raises(ValueError, match="credit note"):
        invoice.cancel(con, d["id"], "too late")
    with pytest.raises(ValueError, match="already written down"):
        invoice.pay(con, d["id"], 100, "Bank", "4471", D)
    invoice.pay(con, d["id"], 1323000, "Cash", "", D)
    d = invoice.get(con, d["id"])
    assert (d["status"], d["rest"], [x["number"] for x in d["payments"]]) == ("paid", 0, ["REC/26-27/001", "REC/26-27/002"])
    assert "Still open: ₹13,230" in text(pdf.receipt(d, d["payments"][0])) and "Paid in full" in text(pdf.receipt(d, d["payments"][1]))


def test_a_payment_typed_wrong(con):
    d = made(con, order(con))
    p = invoice.pay(con, d["id"], 2646000, "UPI", "77", D)
    invoice.unpay(con, p, "Wrong customer")
    d = invoice.get(con, d["id"])
    assert (d["status"], d["rest"]) == ("open", 2646000) and "CANCELLED: Wrong customer" in text(pdf.receipt(d, d["payments"][0]))
    invoice.pay(con, d["id"], 100, "UPI", "77", D)
    assert invoice.get(con, d["id"])["payments"][1]["number"] == "REC/26-27/002"


def test_new_settings_do_not_change_an_old_invoice(con, monkeypatch):
    d = made(con, order(con)); old = text(pdf.make(d))
    for k, v in (("shop", "New Name"), ("address", "Elsewhere"), ("state", "Bihar"), ("gstin", "10AAAAA0000A1Z" + invoice.last("10AAAAA0000A1Z")), ("gst", "no")):
        monkeypatch.setitem(invoice.C, k, v)
    assert text(pdf.make(invoice.get(con, d["id"]))) == old and "CGST 2.5%" in old


def test_a_name_that_cannot_be_printed_gets_no_number(con):
    with pytest.raises(ValueError, match="no font"):
        invoice.make(con, order(con, name="ஜோயா"), HOME, today=D)
    assert made(con, order(con, name="জয়া সেন"))["number"] == "INV/26-27/001"


def test_missing_settings_are_named(monkeypatch):
    monkeypatch.delitem(invoice.C, "gst")
    assert "gst" in invoice.settings_ok()


def test_mail(con):
    d = made(con, order(con))
    assert invoice.send(con, d["id"], pdf.make(d), d["number"], *invoice.letter(d), post.send) == ""
    assert sorted(f.name for f in (post.HERE / "outbox").iterdir()) == ["INV-26-27-001.eml", "INV-26-27-001.pdf"] and invoice.get(con, d["id"])["sent"]
    with pytest.raises(ValueError, match="already has"):
        invoice.cancel(con, d["id"], "after sending")
    def no(*a): raise OSError
    assert "Not sent" in invoice.send(con, d["id"], b"", "x", "x", "x", no) and invoice.get(con, d["id"])["status"] == "open"


# ---- PDF
def text(data):
    import pypdfium2
    return "\n".join(p.get_textpage().get_text_range() for p in pypdfium2.PdfDocument(data)).replace("\r", "")


def test_the_invoice_shows_what_rule_46_asks_for(con):
    d = made(con, order(con, name="जोया सेन"), "Jharkhand", address="5 Test Street, Ranchi 000000", buyer_gstin="20BBBBB0000B1Z7")
    t = text(pdf.make(d))
    for x in ("TAX INVOICE", shop.SHOP, "12 Sample Road", "GSTIN 19AAAAA0000A1ZZ", "INV/26-27/001", "30 December 2026", "5 Test Street", "Jharkhand (20)", "GSTIN 20BBBBB0000B1Z7", "6211", "Cotton kurta", "60 pcs", "₹25,200", "5%", "IGST 5% on ₹25,200", "₹1,260", "reverse charge: No", "Signature", "ORIGINAL FOR RECIPIENT", "₹26,460", "twenty-six thousand four hundred sixty only"):
        assert x in t, x
    assert "SGST" not in t


@pytest.mark.parametrize("p,t", [(100, "one only"), (2094750, "twenty thousand nine hundred forty-seven and fifty paise only"), (123456700, "twelve lakh thirty-four thousand five hundred sixty-seven only"), (1000000000, "one crore only")])
def test_words(p, t):
    assert invoice.words(p) == "Rupees " + t


def test_a_name_is_no_formula_for_excel(con):
    made(con, order(con, name="=1+1 Sen"))
    assert "\"'=1+1 Sen\"" in invoice.month_csv(con, "2026-12")


@pytest.mark.parametrize("bad", ["Kurta,62,5,,", "Kurta,6211,x,,", "Kurta,6211,5,,\nKurta,6211,5,,"])
def test_a_wrong_list_names_the_line(bad, tmp_path, monkeypatch):
    f = tmp_path / "items.csv"; f.write_text("product,hsn,rate,above,rate_above\n" + bad + "\n", encoding="utf-8")
    monkeypatch.setattr(invoice, "ITEMS", f)
    with pytest.raises(ValueError, match="line"):
        invoice.items()


# ---- together with part 5
def test_an_order_of_the_quotation_desk(tmp_path):
    """The real program of part 5 makes the order, this one the invoice, both in one shop.db."""
    other = ROOT.parent / "quotation-desk"
    if not other.exists():
        pytest.skip("only this folder")
    import os
    env = {**os.environ, "SHOP_DB": str(tmp_path / "shop.db")}
    subprocess.run([sys.executable, "-c", "import quote; c = quote.connect(); q = quote.draft(c, 'Joya Sen', 'joya@example.com', None, 'x', [{'product': 'Cotton kurta', 'detail': 'M', 'qty': 60}]); assert quote.send(c, q, lambda d: b'%PDF') == ''; quote.accept(c, q, 'x')"], cwd=other, env=env, check=True)
    r = subprocess.run([sys.executable, "-c", "import invoice as i; c = i.connect(); o = i.waiting(c)[0]; d = i.get(c, i.make(c, o['id'], 'West Bengal')[0]); print(o['total'], d['taxable'], d['total'])"], cwd=ROOT, env=env, capture_output=True, text=True)
    assert r.stdout.split() == ["2520000", "2520000", "2646000"], r.stderr


def test_the_desk(tmp_path, monkeypatch):
    from streamlit.testing.v1 import AppTest
    monkeypatch.setattr(shop, "FILE", tmp_path / "shop.db"); monkeypatch.setattr(post, "HERE", tmp_path); monkeypatch.setattr(post, "settings", lambda: None)
    monkeypatch.setattr("streamlit.get_option", lambda k: "localhost")
    c = invoice.connect(tmp_path / "shop.db"); order(c)
    at = AppTest.from_file(str(ROOT / "desk.py"), default_timeout=30).run()
    click = lambda n: next(b for b in at.button if n in b.label).click().run()
    click("Joya"); click("Make the tax invoice")
    assert not at.exception and "INV/" in at.success[0].value
    at.session_state["page"] = "Invoices"; at.run()
    click("Send by email")
    assert not at.exception and "outbox" in at.success[0].value
    click("Write it down")
    assert not at.exception and invoice.get(c, 1)["status"] == "paid"
    c.close()
