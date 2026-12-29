import re
import sqlite3
import sys
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import brief
import crm
import practice
import shop


@pytest.fixture
def con(tmp_path):
    c = crm.connect(tmp_path / "shop.db")
    yield c
    c.close()


@pytest.fixture
def week(con):
    practice.fill(con)
    return con


def who(con, name="Asha Sen", tel="9000000001", mail=None):
    with con:
        return shop.customer(con, name, tel, mail)


# ---- money
@pytest.mark.parametrize("typed,want", [("2,450", 245000), ("₹2,450.50", 245050), ("0", 0), ("", None), (None, None), (" 72 ", 7200)])
def test_paise(typed, want):
    assert crm.paise(typed) == want


@pytest.mark.parametrize("typed", ["-5", "two", "1.005", "nan", "inf", "1e40", "12 34"])
def test_wrong_amounts(typed):
    with pytest.raises(ValueError):
        crm.paise(typed)


@pytest.mark.parametrize("n,want", [(245000, "₹2,450"), (245050, "₹2,450.50"), (24505000, "₹2,45,050"), (1234567800, "₹1,23,45,678"), (7200, "₹72"), (0, "₹0"), (None, "no price yet")])
def test_rupees(n, want):
    assert crm.rupees(n) == want


# ---- no open deal without a next step
def test_an_open_deal_needs_a_next_step_and_a_day(con):
    a = who(con)
    for step, on in (("", date.today()), ("Call", None), ("  ", date.today())):
        with pytest.raises(ValueError):
            crm.start(con, a, "5 kurta", step, on)
    d = crm.start(con, a, "5 kurta", "Call", date.today())
    with pytest.raises(ValueError):
        crm.talked(con, d, "she thinks about it", "talking")
    assert crm.deals(con)[0]["stage"] == "new" and not crm.story(con, a)          # nothing was saved halfway


def test_the_database_itself_refuses_it(con):
    d = crm.start(con, who(con), "5 kurta", "Call", date.today())
    with pytest.raises(sqlite3.IntegrityError):
        con.execute("UPDATE deals SET next_on = NULL WHERE id = ?", (d,))
    con.rollback()
    with pytest.raises(sqlite3.IntegrityError):
        con.execute("INSERT INTO deals (customer_id, what, stage, created) VALUES (1, 'x', 'new', 'y')")


def test_price_and_reason_are_needed(con):
    d = crm.start(con, who(con), "5 kurta", "Call", date.today())
    with pytest.raises(ValueError, match="price"):
        crm.talked(con, d, "", "won")
    with pytest.raises(ValueError, match="Why"):
        crm.talked(con, d, "", "lost")
    crm.talked(con, d, "ok", "price", "Ask", date.today(), 245000)
    crm.talked(con, d, "yes", "won")
    e = crm.deals(con)[0]
    assert (e["stage"], e["value"], e["next_step"], e["next_on"]) == ("won", 245000, None, None) and e["closed"]
    with pytest.raises(ValueError, match="closed"):
        crm.talked(con, d, "again", "talking", "Call", date.today())
    assert [(m["old"], m["new"]) for m in con.execute("SELECT * FROM moves ORDER BY id")] == [(None, "new"), ("new", "price"), ("price", "won")]


def test_one_enquiry_gives_one_deal(week):
    e = crm.waiting(week)[0]
    crm.start(week, e["customer_id"], e["message"], "Call", date.today(), enquiry=e["id"])
    assert e["id"] not in [x["id"] for x in crm.waiting(week)]
    with pytest.raises(sqlite3.IntegrityError):
        crm.start(week, e["customer_id"], e["message"], "Call", date.today(), enquiry=e["id"])


def test_only_a_question_leaves_the_list_and_stays_in_the_story(week):
    e = crm.waiting(week)[1]
    crm.answered(week, e["id"])
    assert e["id"] not in [x["id"] for x in crm.waiting(week)] and crm.story(week, e["customer_id"])[0]["note"] == f"Answered: {e['message']}"


# ---- the list of the day
def test_today_has_the_longest_waiting_first(week):
    t = crm.today(week)
    assert [d["name"].split()[0] for d in t] == ["Pooja", "Neha", "Meera", "Asha", "Ravi", "Lata", "Imran"]
    assert crm.numbers(week)["late"] == 4 and len(crm.today(week, crm.in_days(2))) == 9 and not crm.today(week, crm.in_days(-30))


def test_numbers(week):
    n = crm.numbers(week, date.today())
    assert {k: v[0] for k, v in n["stages"].items()} == {"new": 0, "talking": 4, "price": 5, "won": 3, "lost": 2}
    assert n["stages"]["price"][1] == 3650000 and n["stages"]["won"][1] == 640000 and dict(n["lost"]) == {"price": 1, "no stock": 1}


# ---- two cards of one person
def test_three_cards_become_one_and_come_apart_again(week):
    a = [r["id"] for r in week.execute("SELECT id FROM customers WHERE name LIKE 'Asha%' ORDER BY id")]
    assert len(a) == 3 and len(crm.story(week, a[0])) == 6
    before = {x: [tuple(s) for s in crm.story(week, x)] for x in a}
    rows = lambda: {t: week.execute(f"SELECT count(*) FROM {t}").fetchone()[0] for t in ("customers", "activities", "enquiries", "deals", "messages", "consents")}
    count = rows()
    assert crm.join(week, a[0], a[1]) and crm.join(week, a[0], a[2]) and not crm.join(week, a[2], a[0])
    assert crm.cards(week, a[2]) == a
    whole = [tuple(s) for s in crm.story(week, a[1])]
    assert sorted(whole) == sorted(s for x in before.values() for s in x) and [s[0] for s in whole] == sorted((s[0] for s in whole), reverse=True)
    assert rows() == count                                                         # nothing was copied or deleted
    assert len([c for c in crm.find(week, "asha")]) == 1
    assert crm.separate(week, a[1]) and crm.separate(week, a[2])
    assert {x: [tuple(s) for s in crm.story(week, x)] for x in a} == before        # exactly as before


def test_a_new_enquiry_with_the_old_email_lands_on_the_joined_card(week):
    a = [r["id"] for r in week.execute("SELECT id FROM customers WHERE name LIKE 'Asha%' ORDER BY id")]
    crm.join(week, a[0], a[1])
    again = who(week, "Asha", None, "asha@example.com")
    assert crm.main(week, again) == a[0]


def test_joining_two_groups(con):
    a, b, c, d = (who(con, n, t) for n, t in (("A", "9000000001"), ("B", "9000000002"), ("C", "9000000003"), ("D", "9000000004")))
    crm.join(con, a, b), crm.join(con, c, d), crm.join(con, b, d)
    assert crm.cards(con, d) == [a, b, c, d] == crm.cards(con, a) and crm.main(con, c) == a


def test_a_family_with_one_phone_stays_two_people(week):
    pairs = crm.maybe_same(week)
    names = lambda i: week.execute("SELECT name FROM customers WHERE id = ?", (i,)).fetchone()[0]
    assert [(names(a), names(b), w) for a, b, w in pairs] == [("Asha Sen", "Asha Sen", "phone number"), ("Asha S", "Asha Sen", "email"), ("Sunita Devi", "Rakesh Devi", "phone number")]
    crm.different(week, pairs[2][1], pairs[2][0])
    assert len(crm.maybe_same(week)) == 2
    assert len(crm.cards(week, pairs[2][0])) == 1


# ---- the AI may only repeat numbers that are in the story
STORY = "5 cotton kurta: Price given, ₹2,450, next step: Ask on 2026-12-27"


@pytest.mark.parametrize("line,ok", [("Wants 5 kurta for ₹2,450", True), ("Wants five kurta", True), ("Price is 2450 rupees", True), ("Wants 6 kurta", False), ("Wants six kurta", False), ("Pays ₹2,540", False), ("Call on 2026-12-27", True), ("Call on 2026-12-28", False), ("Likes one colour", True)])
def test_wrong_numbers_are_thrown_away(line, ok):
    good, bad = brief.check({"wants": line, "last": "not known", "care": ""}, STORY)
    assert (list(good), list(bad)) == ((["wants"], []) if ok else ([], ["wants"]))


def test_the_ai_never_sees_phone_or_email(week):
    for c in week.execute("SELECT * FROM customers").fetchall():
        t = brief.text(week, c["id"])
        assert not re.search(r"9\d{9}|@", t) and "Story:" in t


# ---- copy, base, page
def test_backup_has_the_newest_line(week, tmp_path):
    a = who(week, "Newest", "9111111111")
    f = crm.backup(week, tmp_path / "backup")
    c = sqlite3.connect(f)
    assert c.execute("SELECT id FROM customers WHERE name = 'Newest'").fetchone()[0] == a
    c.close()


def test_same_shop_file_and_same_enquiries_table_as_part_1():
    other = ROOT.parent
    if not (other / "lead-desk").exists():
        pytest.skip("only in the full repository")
    for p in ("shop-base", "lead-desk"):
        assert (other / p / "shop.py").read_bytes() == (ROOT / "shop.py").read_bytes()
    assert crm.ENQUIRIES.strip() in (other / "lead-desk/leads.py").read_text(encoding="utf-8")


def test_practice_data_does_not_touch_real_customers(week):
    with pytest.raises(SystemExit):
        practice.fill(week)


def test_the_page(tmp_path, monkeypatch):
    from streamlit.testing.v1 import AppTest
    import streamlit as st
    f = tmp_path / "shop.db"
    monkeypatch.setattr(shop, "FILE", f)
    c = crm.connect()
    practice.fill(c)
    real = st.get_option
    monkeypatch.setattr(st, "get_option", lambda k: "localhost" if k == "server.address" else real(k))
    app = AppTest.from_file(str(ROOT / "desk.py"), default_timeout=30).run()
    assert not app.exception and app.metric[0].value == "7" and app.metric[2].value == "₹36,500"
    press = lambda k: [b for b in app.button if (b.key or "").startswith(k)][0].click().run()
    press("t")
    assert not app.exception and app.header
    n = len(crm.maybe_same(c))
    press("j")
    assert not app.exception and len(crm.maybe_same(c)) == n - 1
    c.close()


def test_the_page_stays_closed_for_others(monkeypatch, tmp_path):
    from streamlit.testing.v1 import AppTest
    monkeypatch.setattr(shop, "FILE", tmp_path / "shop.db")
    app = AppTest.from_file(str(ROOT / "desk.py"), default_timeout=30).run()
    assert app.error and not app.metric
