import json, sys
from datetime import datetime, timedelta
from email.message import EmailMessage
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import post
import practice
import shop
import support

DOCS = support.documents()
no = lambda title: next(i for i, (t, _) in enumerate(DOCS, 1) if t == title)


@pytest.fixture
def con(tmp_path, monkeypatch):
    monkeypatch.setattr(post, "HERE", tmp_path)
    monkeypatch.setattr(post, "settings", lambda: None)
    c = support.connect(tmp_path / "shop.db")
    yield c
    c.close()


def raw(text="Hello", subject="Help", sender="Asha Sen <asha@example.com>", id="<a@x>", html=None, **more):
    m = EmailMessage()
    m["From"], m["Subject"] = sender, subject
    if id:
        m["Message-ID"] = id
    for k, v in more.items():
        m[k.replace("_", "-")] = v
    if html:
        m.set_content(html, subtype="html")
    else:
        m.set_content(text)
    return m.as_bytes()


def ticket(con, text="The kurta is torn", **k):
    assert support.save(con, post.read(raw(text, **k)))
    return con.execute("SELECT max(id) FROM tickets").fetchone()[0]


# ---- mails
def test_the_words_of_a_mail():
    assert post.read(raw("New words\n\nOn Mon, 1 Feb 2027 shop wrote:\n> old words"))["text"] == "New words"
    assert "alert" not in post.read(raw(html="<style>x</style><p>Torn &amp; old</p><script>alert(1)</script>"))["text"]
    assert "Torn & old" in post.read(raw(html="<p>Torn &amp; old</p>"))["text"]
    assert post.read(raw("फटा हुआ है"))["text"] == "फटा हुआ है"


def test_robots_get_no_ticket():
    for k in ({"Auto_Submitted": "auto-replied"}, {"Precedence": "bulk"}, {"List_Unsubscribe": "<x>"}, {"sender": "no-reply@bank.example.com"}, {"sender": "MAILER-DAEMON@x.example.com"}, {"sender": "nothing"}):
        assert post.read(raw(**k)) is None


def test_the_time_of_a_mail():
    now = datetime.now()
    assert abs(post.read(raw(Date="Fri, 1 Jan 2100 10:00:00 +0530"))["at"] - now) < timedelta(seconds=5)
    assert abs(post.read(raw(Date="rubbish"))["at"] - now) < timedelta(seconds=5)
    old = (now - timedelta(hours=3)).astimezone()
    assert abs(post.read(raw(Date=old.strftime("%a, %d %b %Y %H:%M:%S %z")))["at"] - (now - timedelta(hours=3))) < timedelta(seconds=5)


def test_same_mail_twice_is_one_ticket(con):
    ticket(con)
    assert support.save(con, post.read(raw("The kurta is torn"))) == 0
    x = post.read(raw("No id", id=None))
    assert support.save(con, x) == 1 and support.save(con, x) == 0
    assert con.execute("SELECT count(*) FROM tickets").fetchone()[0] == 2


def test_an_answer_goes_into_the_old_ticket_but_not_from_a_stranger(con):
    t = ticket(con)
    con.execute("UPDATE tickets SET kind = 'damaged', status = 'waiting'")
    con.commit()
    support.save(con, post.read(raw("Any news?", id="<b@x>", In_Reply_To="<a@x>")))
    assert tuple(con.execute("SELECT count(*), max(status), max(kind) FROM tickets").fetchone()) == (1, "open", None)
    support.save(con, post.read(raw("Send it to me", id="<c@x>", In_Reply_To="<a@x>", sender="thief@example.com")))
    assert con.execute("SELECT count(*) FROM tickets").fetchone()[0] == 2 and support.last(con, t)["text"] == "Any news?"


# ---- deadline
AT = datetime(2027, 3, 5, 11, 0)


def test_the_clock_runs_only_in_opening_hours():
    assert support.open_hours(AT, 4) == AT + timedelta(hours=4)
    assert support.open_hours(AT.replace(hour=18), 4) == datetime(2027, 3, 6, 12, 0)
    assert support.open_hours(AT.replace(hour=23), 1) == datetime(2027, 3, 6, 11, 0)
    assert support.open_hours(AT.replace(hour=3), 1) == AT
    assert support.open_hours(AT, 12) == datetime(2027, 3, 6, 13, 0)
    assert support.open_hours(AT.replace(hour=20), 1) == datetime(2027, 3, 6, 11, 0)


def test_a_word_makes_it_urgent():
    assert support.deadline("question", "I need it for a wedding", AT) == (AT + timedelta(hours=1), "wedding")
    assert support.deadline("damaged", "Torn", AT) == (AT + timedelta(hours=4), None)
    assert support.urgent_word("shaadi hai!") == "shaadi" and support.urgent_word("शादी है") == "शादी" and support.urgent_word("Kal hi mila tha, today is Friday") is None and support.urgent_word("courtesy, todays") is None


def test_the_board_shows_the_earliest_deadline_first(con):
    a, b, c = (ticket(con, x, id=f"<{x[0]}@x>") for x in ("Question", "Torn", "Wedding"))
    for t, k in ((a, "question"), (b, "damaged"), (c, "damaged")):
        support.set_kind(con, t, k)
    assert [t["id"] for t in support.board(con)] == [c, b, a]


# ---- the draft and the comparison
def test_every_number_must_stand_in_the_used_paragraphs():
    f = lambda a, *used, mail="": support.compare(a, [no(u) for u in used], DOCS, mail)
    assert f("You can exchange it within 7 days with the bill, if the label is on.", "Exchange") == []
    assert f("Free from 1500 rupees.", "Delivery time and cost") == []
    assert f("You can exchange it, if you have 99 labels.", "Exchange") == ["“99” is not in your documents."]
    assert f("We return the extra amount within 7 days.", "Paid two times") == ["“7” stands in “Exchange”, but the AI did not name this paragraph."]
    assert f("Your order 1042 is late.", "Late parcel", mail="order 1042") == ["“1042” comes only from the customer’s mail."]


def test_every_promise_must_stand_there_too():
    f = lambda a, *used: support.compare(a, [no(u) for u in used], DOCS, "")
    assert len(f("We will refund it, if you want.", "Exchange")) == 1 and f("We refund the extra amount.", "Paid two times") == [] and len(f("We give you a discount.", "Sizes")) == 1
    assert f("Feel at ease, it is a freedom.", "Sizes") == []
    assert "Answer this one yourself" in f("A colleague will check it.")[0]


def test_the_mistake_of_our_first_test_is_found_now():
    """The customer did not like the colour. The AI promised the money. The rule says: only if we do not have the right item."""
    x = next(x for x in json.loads((ROOT / "tests/first_run.json").read_text(encoding="utf-8"))["rows"] if x["subject"] == "Money back please")
    assert x["warnings"] == [] and "We will return your money by UPI within 5 working days" in x["answer"]
    now = support.compare(x["answer"], [no(t) for t in x["used"]], DOCS, x["text"])
    assert len(now) == 1 and "If we do not have the right item" in now[0]


def test_a_wrong_number_of_the_ai_is_thrown_away(monkeypatch):
    monkeypatch.setattr(support, "ask", lambda *a: {"used": [99, 1, 1, 0, True], "answer": " Yes. "})
    assert support.write("s", "t", DOCS) == ([1], "Yes.")
    monkeypatch.setattr(support, "ask", lambda *a: {"kind": "alien"})
    assert support.kind_of("s", "t") == "other"


def fake(monkeypatch):
    n = []
    def ask(rules, text, form):
        n.append(text)
        return {"kind": "damaged"} if "kind" in form["properties"] else {"used": [no("Damaged or wrong item")], "answer": "Sorry. Please send a photo within 48 hours."}
    monkeypatch.setattr(support, "ask", ask)
    return n


def test_the_whole_way(con, monkeypatch):
    n = fake(monkeypatch)
    t = ticket(con)
    support.think(con)
    support.think(con)                                         # nothing new: the AI is not asked again
    d = con.execute("SELECT * FROM drafts").fetchone()
    assert len(n) == 2 and json.loads(d["warnings"]) == [] and json.loads(d["used"])[0][0] == "Damaged or wrong item"
    assert not list(post.HERE.glob("outbox/*"))                # nothing goes out by itself
    assert support.answer(con, t, d["text"]) == ""
    mail = post.email.message_from_bytes(next(post.HERE.glob("outbox/*")).read_bytes(), policy=post.email.policy.default)
    assert mail["To"] == "asha@example.com" and mail["In-Reply-To"] == "<a@x>" and mail["Subject"] == "Re: Help" and "Hello Asha," in mail.get_content()
    assert support.answer(con, t, "again") != "" and len(list(post.HERE.glob("outbox/*"))) == 1
    assert con.execute("SELECT status FROM tickets").fetchone()[0] == "waiting" and support.board(con) == []


def test_a_person_repairs_the_draft(con, monkeypatch):
    monkeypatch.setattr(support, "ask", lambda r, t, form: {"kind": "refund"} if "kind" in form["properties"] else {"used": [no("Money back")], "answer": "We return your money within 5 working days."})
    t = ticket(con)
    support.think(con)
    assert len(json.loads(con.execute("SELECT warnings FROM drafts").fetchone()[0])) == 1
    assert support.check_again(con, t, "We return the money if we do not have the right item.") == [] != support.check_again(con, t, "You get 900 rupees, if you like.")


def test_same_deadline_the_harder_kind_first(con):
    a, b = ticket(con, "I need it tomorrow", id="<1@x>"), ticket(con, "Torn, wedding", id="<2@x>")
    support.set_kind(con, a, "question"), support.set_kind(con, b, "damaged")
    assert [t["id"] for t in support.board(con)] == [b, a]


def test_the_customer_writes_again_and_the_ai_sees_the_story(con, monkeypatch):
    n = fake(monkeypatch)
    t = ticket(con)
    support.think(con)
    support.answer(con, t, "Please send a photo.")
    ours = support.last(con, t, "shop")["mail_id"]
    support.save(con, post.read(raw("Here it is", id="<z@x>", In_Reply_To=ours)))
    support.think(con)
    assert "Please send a photo." in n[-1] and len(support.board(con)) == 1
    assert support.answer(con, t, "Thank you, we come and collect it.") == ""


def test_the_wedding_still_counts_in_the_second_mail(con):
    t = ticket(con, "Torn. The wedding is near")
    support.save(con, post.read(raw("Here is my address", id="<b@x>", In_Reply_To="<a@x>")))
    support.set_kind(con, t, "question")
    assert support.board(con)[0]["urgent"] == "wedding"


def test_a_reminder_does_not_start_the_clock_again(con):
    old = (datetime.now() - timedelta(days=2)).astimezone().strftime("%a, %d %b %Y %H:%M:%S %z")
    t = ticket(con, "Torn", Date=old)
    support.set_kind(con, t, "damaged")
    due = support.board(con)[0]["due"]
    support.save(con, post.read(raw("Hello? Any answer?", id="<b@x>", In_Reply_To="<a@x>")))
    support.set_kind(con, t, "damaged")
    assert support.board(con)[0]["due"] == due


def test_the_customer_wrote_again_while_the_desk_was_open(con):
    t = ticket(con)
    seen = support.last(con, t)["id"]
    support.save(con, post.read(raw("Wait, it is the red one", id="<b@x>", In_Reply_To="<a@x>")))
    assert "written again" in support.answer(con, t, "Hello", seen=seen) and len(support.board(con)) == 1
    assert support.answer(con, t, "Hello", seen=support.last(con, t)["id"]) == ""


def test_a_form_on_a_website():
    x = post.read(raw(sender="Website <wordpress@shop.example.com>", Reply_To="Ravi Das <ravi@example.com>"))
    assert (x["email"], x["name"]) == ("ravi@example.com", "Ravi Das")
    assert post.read(raw(sender="Website <no-reply@shop.example.com>", Reply_To="ravi@example.com"))["name"] == "ravi"


def test_empty_documents_are_told(con, monkeypatch, tmp_path):
    monkeypatch.setattr(support, "DOCS", tmp_path)
    ticket(con)
    said = []
    support.think(con, lambda *x: said.append(x))
    assert said[0][0] == "documents" and "##" in said[0][1]


def test_mail_server_says_no(con, monkeypatch):
    fake(monkeypatch)
    t = ticket(con)
    def broken(*a): raise OSError("no net")
    assert "Not sent" in support.answer(con, t, "Hi", broken)
    assert len(support.board(con)) == 1 and support.answer(con, t, "Hi") == ""


def test_without_the_ai_no_ticket_is_lost(con, monkeypatch):
    def off(*a): raise support.requests.ConnectionError()
    monkeypatch.setattr(support, "ask", off)
    t = ticket(con)
    said = []
    support.think(con, lambda *x: said.append(x[0]))
    assert said == ["no AI"] and support.board(con)[0]["id"] == t and support.answer(con, t, "Hello") == ""


def test_practice_mails_and_no_secrets_in_git(con, monkeypatch):
    assert len(practice.MAILS) == 8 and "secrets.toml" in (ROOT / ".gitignore").read_text()
    assert all(k in support.HOURS for k in support.KINDS) and support.HOURS["damaged"] == 4


def test_chats_of_part_three(con):
    if not (ROOT.parent / "whatsapp-desk/bot.py").exists():
        pytest.skip("only in the full repository")
    sys.path.append(str(ROOT.parent / "whatsapp-desk"))
    import bot
    con.executescript(bot.TABLES)
    who = shop.customer(con, "Ravi", "9000000002")
    chat = con.execute("INSERT INTO chats (customer_id, number, mode) VALUES (?, '1', 'person')", (who,)).lastrowid
    say = lambda by, text: con.execute("INSERT INTO chat_lines (chat_id, by, text, status, at) VALUES (?, ?, ?, 'done', ?)", (chat, by, text, shop.now()))
    say("customer", "Torn!"), say("bot", "A person will answer you.")
    con.commit()
    support.from_whatsapp(con), support.from_whatsapp(con)
    t = support.board(con)
    assert len(t) == 1 and t[0]["channel"] == "whatsapp" and "cannot" in support.answer(con, t[0]["id"], "Hi")
    say("person", "Sorry!")
    con.commit()
    support.from_whatsapp(con)
    assert support.board(con) == []


def test_real_run_file():
    f = ROOT / "tests/real_run.json"
    if f.exists():
        r = json.loads(f.read_text(encoding="utf-8"))
        for x in r["rows"] + r["practice"]:
            assert x["warnings"] == support.compare(x["answer"], [no(t) for t in x["used"]], DOCS, f"{x['subject']} {x['text']}")


class FakeBox:
    """A small IMAP mailbox."""
    def __init__(self, *a, **k): FakeBox.seen = []
    login = select = lambda s, *a: None
    def search(s, *a): return "OK", [b"1 2"]
    def fetch(s, i, what): assert "PEEK" in what; return "OK", [(b"", raw("Torn") if i == b"1" else raw(Precedence="bulk", id="<n@x>"))]
    def store(s, i, *a): FakeBox.seen.append(i)
    def logout(s): pass


def test_gmail_newsletters_stay_unread(con, monkeypatch):
    monkeypatch.setattr(post, "settings", lambda: {"address": "a", "app_password": "b"})
    monkeypatch.setattr(post.imaplib, "IMAP4_SSL", FakeBox)
    assert post.fetch(lambda m: support.save(con, m)) == 1 and FakeBox.seen == [b"1"]
