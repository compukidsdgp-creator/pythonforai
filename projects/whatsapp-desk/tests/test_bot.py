import hashlib, hmac, json, sqlite3, sys, threading, time
from datetime import datetime, timedelta
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import bot
import meta
import shop

NOW = datetime(2027, 2, 26, 18, 0)
USER, NUMBER = "IN.13491208655302741918", "919000000001"
TITLES = [t for t, _ in bot.answers()]


@pytest.fixture
def con(tmp_path):
    c = bot.connect(tmp_path / "shop.db")
    yield c
    c.close()


@pytest.fixture
def out(monkeypatch):
    """What went out. The AI is replaced: it picks the number that stands in the message, or 0."""
    sent = []
    monkeypatch.setattr(bot, "pick", lambda text, all_: int(text[-1]) if text[-1:].isdigit() else 0)
    def send(to, words):
        sent.append((to, words))
        return f"out-{len(sent)}"
    send.all = sent
    return send


def come(con, out, text, at=NOW, user=USER, number=NUMBER, name="Asha Sen", id=None, now=None):
    line = bot.save(con, id or f"in-{time.time_ns()}", user, number, name, text, at)
    return bot.work(con, line, out, now or at)


def chat(con): return con.execute("SELECT * FROM chats").fetchone()


def payload(text="Hello 1", id="wamid.1", at=NOW, user=USER, number=NUMBER, kind="text"):
    m = {"id": id, "timestamp": str(int(at.timestamp())), "type": kind, "from_user_id": user}
    if kind == "text": m["text"] = {"body": text}
    c = {"profile": {"name": "Asha Sen"}, "user_id": user}
    if number: m["from"] = c["wa_id"] = number
    return {"object": "whatsapp_business_account", "entry": [{"id": "1", "changes": [{"field": "messages", "value": {"messaging_product": "whatsapp", "contacts": [c], "messages": [m]}}]}]}


# ---- the door
def test_signature():
    good = "sha256=" + hmac.new(b"s", b"{}", hashlib.sha256).hexdigest()
    assert bot.genuine(b"{}", good, "s")
    for body, head, secret in ((b"{ }", good, "s"), (b"{}", good, "other"), (b"{}", None, "s"), (b"{}", "", "s"), (b"{}", "sha256=é", "s"), (b"{}", good[7:], "s"), (b"{}", good, "")):
        assert not bot.genuine(body, head, secret)


def test_read_with_and_without_a_number():
    assert list(bot.read(payload())) == [("wamid.1", USER, NUMBER, "Asha Sen", "Hello 1", NOW)]
    assert list(bot.read(payload(number=None))) == [("wamid.1", USER, None, "Asha Sen", "Hello 1", NOW)]
    assert list(bot.read(payload(kind="image")))[0][4] is None
    assert not list(bot.read({})) and not list(bot.read({"entry": [{"changes": [{"value": {"statuses": [{"id": "x", "status": "sent"}]}}]}]}))


# ---- the owner's words, or a person
def test_the_answer_is_word_for_word_from_the_file(con, out):
    assert come(con, out, "Sunday open? 1") == TITLES[0]
    assert out.all == [({"to": NUMBER}, dict(bot.answers())[TITLES[0]] + "\n\n" + bot.HELLO)]
    come(con, out, "address? 2", NOW + timedelta(minutes=1))
    assert out.all[1][1] == dict(bot.answers())[TITLES[1]]                          # the notice comes once in 24 hours
    come(con, out, "again 2", NOW + timedelta(hours=25))
    assert bot.HELLO in out.all[2][1]


def test_no_answer_calls_a_person_and_the_bot_keeps_quiet(con, out):
    assert come(con, out, "My order is torn!") == "person"
    assert out.all[-1][1] == bot.CALLED and chat(con)["mode"] == "person"
    assert come(con, out, "open? 1", NOW + timedelta(minutes=1)) == "quiet" and len(out.all) == 1


@pytest.mark.parametrize("word", ["PERSON", "person!", " Human ", "insaan"])
def test_the_word_person(con, out, word):
    assert come(con, out, word) == "person"


def test_a_picture_goes_to_a_person(con, out):
    assert come(con, out, None) == "person"


def test_stop_and_start(con, out):
    come(con, out, "hi 1")
    assert come(con, out, "Stop.", NOW + timedelta(minutes=1)) == "stop" and out.all[-1][1] == bot.STOPPED
    n = len(out.all)
    for t in ("open? 1", "person", "STOP"):
        assert come(con, out, t, NOW + timedelta(minutes=2)) == ("stop" if t == "STOP" else "quiet")
    assert len(out.all) == n
    assert come(con, out, "START", NOW + timedelta(minutes=3)) == "start" and chat(con)["mode"] == "bot"


def test_without_ai_a_person_answers(con, out, monkeypatch):
    def broken(*a): raise ConnectionError
    monkeypatch.setattr(bot, "pick", broken)
    assert come(con, out, "open? 1") == "person"


@pytest.mark.parametrize("text,yes", [("The kurta I got yesterday is torn", True), ("Can I return it and get my money back?", True), ("Kurta PHATA nikla!!", True), ("unbroken 1", False), ("tornado print 1", False), ("Exchange 1", False)])
def test_trouble_never_reaches_the_ai(con, out, text, yes):
    assert (come(con, out, text) == "person" and out.all[-1][1] == bot.CALLED) if yes else not bot.trouble(text)


def test_the_word_rule_covers_both_mistakes_of_the_real_run_and_breaks_no_right_answer():
    rows = json.loads((ROOT / "tests/real_run.json").read_text(encoding="utf-8"))["rows"]
    wrong = [r["text"] for r in rows if r["ai"] not in (0, r["ours"])]
    assert len(rows) == 40 and len(wrong) == 2 and all(bot.trouble(t) for t in wrong)
    assert not any(bot.trouble(r["text"]) for r in rows if r["ai"] and r["ai"] == r["ours"])


@pytest.mark.parametrize("text", ["कुर्ता फटा हुआ है", "कल वाला कुर्ता फट गया", "ख़राब निकला", "खराब निकला", "रिफ़ंड चाहिए", "मेरे पैसे वापस करो", "kurta phat gaya", "kurta fat gaya", "button tut gaya", "phate hue kapde", "बटन टूटे हुए हैं", "मेरे पैसे लौटा दो", "ye tuta hua hai", "it is defective"])
def test_trouble_in_hindi_letters_too(con, out, text):
    assert come(con, out, text) == "person"


def test_hindi_letters_make_no_false_alarm():
    assert not any(map(bot.trouble, ["संडे को खुला है?", "फटाफट भेज दो", "कुर्ता कितने का है?", "फ़ोटो भेजिए"]))


@pytest.mark.parametrize("word,mode", [("स्टॉप", "stop"), ("Stop please", "stop"), ("इंसान", "person"), ("I cannot stop smiling 1", "bot")])
def test_stop_and_person_in_hindi(con, out, word, mode):
    come(con, out, word)
    assert chat(con)["mode"] == mode


def test_hello_and_thanks_do_not_close_the_bot(con, out):
    assert come(con, out, "Hello!") == "hello" and TITLES[0] in out.all[0][1] and bot.HELLO in out.all[0][1]
    assert come(con, out, "ok thanks", NOW + timedelta(minutes=1)) == "quiet" and len(out.all) == 1
    assert come(con, out, "price 3", NOW + timedelta(minutes=2)) == TITLES[2]


def test_stop_counts_at_once(con, out, monkeypatch):
    """STOP comes while the AI still thinks about the older question."""
    def slow(*a):
        bot.save(con, "later", USER, NUMBER, "Asha", "STOP", NOW)
        return 1
    monkeypatch.setattr(bot, "pick", slow)
    assert come(con, out, "open?") == "quiet" and not out.all
    bot.work(con, 2, out, NOW)
    assert [w for _, w in out.all] == [bot.STOPPED] and chat(con)["mode"] == "stop"


@pytest.mark.parametrize("bad", ["", "## Hours\nWe are open.\n\n## Payment\n", "no title here"])
def test_a_mistake_in_the_answers_file_loses_nobody(con, out, tmp_path, monkeypatch, bad):
    f = tmp_path / "answers.md"; f.write_text(bad, encoding="utf-8")
    monkeypatch.setattr(bot, "ANSWERS", f)
    with pytest.raises(ValueError, match="answers.md"): bot.answers()
    assert come(con, out, "open? 1") == "person"


def test_answers_saved_by_windows_notepad(tmp_path, monkeypatch):
    f = tmp_path / "answers.md"; f.write_text("## A\none\n## B\ntwo", encoding="utf-8-sig")
    monkeypatch.setattr(bot, "ANSWERS", f)
    assert bot.answers() == [("A", "one"), ("B", "two")]


def test_any_other_mistake_calls_a_person(con, out, monkeypatch):
    now = datetime.now()
    line = bot.save(con, "a", USER, NUMBER, "Asha", "open? 1", now)
    monkeypatch.setattr(bot, "decide", lambda *a: 1 / 0)
    assert bot.handle(con, line, out) == "person" and chat(con)["mode"] == "person"
    bot.save(con, "b", USER, NUMBER, "Asha", "hello?", now)
    bot.catch_up(con, out)
    assert not con.execute("SELECT 1 FROM chat_lines WHERE status IN ('new', 'working')").fetchone()


# ---- time
def test_a_late_message_is_for_a_person_and_a_very_late_one_gets_no_words(con, out):
    assert come(con, out, "open? 1", NOW, now=NOW + timedelta(hours=2)) == "person" and len(out.all) == 1
    assert come(con, out, "open? 1", NOW, user="IN.2", number="919000000002", now=NOW + timedelta(hours=30)) == "person" and len(out.all) == 1


def test_24_hours(con, out):
    come(con, out, "hi 1")
    n = chat(con)["id"]
    assert bot.say(con, n, "late", "person", out, now=NOW + timedelta(hours=23, minutes=59)) == ""
    assert "24 hours" in bot.say(con, n, "too late", "person", out, now=NOW + timedelta(hours=24)) and out.all[-1][1] == "late"


# ---- money and loops
def test_the_bot_stops_before_the_free_replies_are_used_up(con, out, monkeypatch):
    monkeypatch.setattr(bot, "MONTH_CAP", 2)
    for i in range(4):
        come(con, out, "open? 1", NOW, user=f"IN.{i}", number=f"91900000001{i}")
    assert len(out.all) == 2 and con.execute("SELECT count(*) FROM chats WHERE mode = 'person'").fetchone()[0] == 2
    come(con, out, "open? 1", datetime(2027, 3, 1, 9), user="IN.9", number=None)
    assert len(out.all) == 3                                                        # a new month


def test_two_bots_do_not_talk_forever(con, out):
    for i in range(50):
        come(con, out, "ping 1", NOW + timedelta(seconds=i))
    assert len(out.all) == bot.PER_CHAT + 1 and chat(con)["mode"] == "person"


def test_nothing_gets_past_the_brake(con, out, monkeypatch):
    monkeypatch.setattr(bot, "MONTH_CAP", 2)
    for i, t in enumerate(["open? 1", "open? 1", "STOP", "START", "person", "torn", None, "hello"] * 3):
        come(con, out, t, user=f"IN.{i}", number=None)
    assert len(out.all) == 2


def test_stop_and_start_forever(con, out):
    for i in range(60):
        come(con, out, ("STOP", "START")[i % 2], NOW + timedelta(seconds=i))
    assert len(out.all) == bot.PER_CHAT + 1 and chat(con)["mode"] == "bot"


# ---- once, and never lost
def test_the_same_message_twice(con, out):
    assert bot.save(con, "wamid.1", USER, NUMBER, "Asha", "open? 1", NOW)
    assert bot.save(con, "wamid.1", USER, NUMBER, "Asha", "open? 1", NOW) is None
    assert bot.work(con, 1, out, NOW) == TITLES[0] and bot.work(con, 1, out, NOW) == "already done" and len(out.all) == 1


def test_twenty_copies_at_the_same_moment(tmp_path):
    f, got = tmp_path / "s.db", []
    bot.connect(f).close()
    def go():
        c = bot.connect(f); got.append(bot.save(c, "wamid.1", USER, NUMBER, "Asha", "open? 1", NOW)); c.close()
    t = [threading.Thread(target=go) for _ in range(20)]
    [x.start() for x in t], [x.join() for x in t]
    assert len(got) == 20 and sum(x is not None for x in got) == 1


def test_after_a_crash(con, out):
    now = datetime.now().replace(microsecond=0)
    a = bot.save(con, "a", USER, NUMBER, "Asha", "open? 1", now)
    b = bot.save(con, "b", "IN.2", "919000000002", "Ravi", "open? 1", now)
    with con: con.execute("UPDATE chat_lines SET status = 'working' WHERE id = ?", (a,))
    bot.catch_up(con, out)
    assert len(out.all) == 1 and out.all[0][0] == {"to": "919000000002"}            # b is answered, a goes to a person: no answer twice
    assert [r["mode"] for r in con.execute("SELECT mode FROM chats ORDER BY id")] == ["person", "bot"] and not con.execute("SELECT 1 FROM chat_lines WHERE status IN ('new', 'working')").fetchone()


def test_a_person_takes_over_while_the_ai_thinks(con, out, monkeypatch):
    def slow(*a):
        with con: con.execute("UPDATE chats SET mode = 'person'")
        return 1
    monkeypatch.setattr(bot, "pick", slow)
    assert come(con, out, "open?") == "quiet" and not out.all


def test_not_sent_is_seen(con, out):
    def broken(to, words): raise ConnectionError
    come(con, broken, "open? 1")
    assert chat(con)["mode"] == "person" and con.execute("SELECT status FROM chat_lines WHERE by = 'bot'").fetchone()[0] == "failed" and bot.sent_this_month(con, NOW) == 0
    come(con, out, "x 1", user="IN.5", number="919000000005")
    bot.report(con, "out-1", "failed")
    assert con.execute("SELECT mode FROM chats WHERE user_id = 'IN.5'").fetchone()[0] == "person"


# ---- who is it?
def test_one_person_with_number_then_username(con, out):
    come(con, out, "hi 1", user=None)
    come(con, out, "hi 1", NOW + timedelta(minutes=1))                             # the same number, now with Meta's user id
    come(con, out, "hi 1", NOW + timedelta(minutes=2), number=None)                # and now without the number
    assert con.execute("SELECT count(*) FROM chats").fetchone()[0] == 1 and chat(con)["number"] == NUMBER
    come(con, out, "hi 1", user="IN.77", number=None, name="Only Username")
    assert out.all[-1][0] == {"recipient": "IN.77"} and con.execute("SELECT count(*) FROM chats").fetchone()[0] == 2


def test_the_card_of_the_shop_is_used(con, out):
    with con: a = shop.customer(con, "Asha Sen", "9000000001")
    come(con, out, "hi 1")
    assert chat(con)["customer_id"] == a
    assert [r["note"].split(",")[0] for r in con.execute("SELECT note FROM activities ORDER BY id")] == ["WhatsApp"] * 2


def test_a_number_that_now_belongs_to_somebody_else(con, out):
    come(con, out, "hi 1")
    come(con, out, "hi 1", NOW + timedelta(minutes=1), user="IN.NEW", name="Ravi")
    assert con.execute("SELECT count(*) FROM chats").fetchone()[0] == 2


def test_the_mini_crm_gets_a_line(tmp_path, out):
    crm = ROOT.parent / "mini-crm"
    if not crm.exists(): pytest.skip("only in the full repository")
    import subprocess
    f = tmp_path / "shop.db"
    look = f"import sys; sys.path.insert(0, {str(crm)!r}); import crm; c = crm.connect({str(f)!r}); print([e['message'] for e in crm.waiting(c)], len(crm.story(c, 1)))"
    subprocess.run([sys.executable, "-c", look], check=True)
    c = bot.connect(f)
    come(c, out, "I want 20 kurta")
    c.close()
    assert "['I want 20 kurta'] " in subprocess.run([sys.executable, "-c", look], check=True, capture_output=True, text=True).stdout


# ---- the answers file and the AI
def test_the_rules_for_the_ai_did_not_change():
    assert bot.RULES.startswith("You sort WhatsApp messages of a clothing shop. The messages mix English and Hindi")


def test_answers_file():
    a = bot.answers()
    assert len(a) == 7 and all(t and x and len(x) < 1000 for t, x in a)


@pytest.mark.parametrize("raw,want", [(3, 3), (0, 0), (99, 0), (-1, 0), ("2", 0), (True, 0), (None, 0)])
def test_only_numbers_from_the_list(monkeypatch, raw, want):
    class R:
        raise_for_status = lambda s: None
        json = lambda s: {"message": {"content": json.dumps({"answer": raw})}}
    monkeypatch.setattr(bot.requests, "post", lambda *a, **k: R())
    assert bot.pick("hi", bot.answers()) == want


def test_what_is_not_a_question_is_skipped_and_what_is_broken_hides_nothing():
    d = payload("open?")
    ms = d["entry"][0]["changes"][0]["value"]["messages"]
    good = dict(ms[0])
    ms[:0] = [{**good, "type": "reaction", "reaction": {"emoji": "👍"}}, {**good, "type": "system"}, {"id": "x", "type": "text"}, {**good, "text": None}, {k: v for k, v in good.items() if k != "timestamp"}, "?"]
    ms += [{**good, "id": "p", "type": "image", "image": {"caption": "is this torn?"}}, {**good, "id": "s", "text": {"body": "a\ud800b"}}]
    got = list(bot.read(d))
    assert [(g[0], g[4]) for g in got] == [("wamid.1", "open?"), ("p", bot.NO_TEXT + " is this torn?"), ("s", "a?b")]
    assert list(bot.read([])) == list(bot.reports([])) == []


def test_practice_goes_on(tmp_path):
    import os, subprocess
    r = subprocess.run([sys.executable, "practice.py"], cwd=ROOT, env={**os.environ, "SHOP_DB": str(tmp_path / "shop.db"), "PYTHONIOENCODING": "utf-8"}, input="torn\nhello\n\n", capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0 and "Practice goes on" in r.stdout and "You can ask about" in r.stdout


# ---- the whole way through the server
@pytest.fixture
def web(tmp_path, monkeypatch, out):
    from fastapi.testclient import TestClient
    for k in meta.NEEDED: monkeypatch.setenv(k, "test-" + k)
    monkeypatch.setattr(shop, "FILE", tmp_path / "shop.db")
    monkeypatch.setattr(meta, "send", out)
    import server
    with TestClient(server.app) as c:
        yield c


def post(web, data, secret="test-WA_APP_SECRET"):
    body = json.dumps(data).encode()
    return web.post("/webhook", content=body, headers={"X-Hub-Signature-256": "sha256=" + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()}).status_code


def test_server(web, out):
    assert web.get("/webhook", params={"hub.mode": "subscribe", "hub.verify_token": "test-WA_VERIFY", "hub.challenge": "1158201444"}).text == "1158201444"
    assert web.get("/webhook", params={"hub.mode": "subscribe", "hub.verify_token": "wrong", "hub.challenge": "1"}).status_code == 403
    now = datetime.now()
    assert post(web, payload(at=now), "wrong") == 403 and not out.all
    assert [post(web, payload(at=now)) for _ in range(3)] == [200] * 3               # Meta repeats: one answer
    for _ in range(100):
        if out.all: break
        time.sleep(.05)
    time.sleep(.2)
    assert len(out.all) == 1 and web.get("/docs").status_code == 404


def test_server_needs_its_secrets():
    import os, subprocess
    r = subprocess.run([sys.executable, "-c", "import server"], cwd=ROOT, env={k: v for k, v in os.environ.items() if k not in meta.NEEDED}, capture_output=True, text=True)
    assert r.returncode == 1 and "WA_TOKEN" in r.stderr and "Traceback" not in r.stderr


def test_what_goes_to_meta(monkeypatch):
    for k in meta.NEEDED: monkeypatch.setenv(k, k.lower())
    seen = {}
    class R:
        raise_for_status = lambda s: None
        json = lambda s: {"messages": [{"id": "wamid.X"}]}
    monkeypatch.setattr(meta.requests, "post", lambda url, **k: seen.update(url=url, **k) or R())
    assert meta.send({"recipient": "IN.1"}, "Hello") == "wamid.X"
    assert seen["url"].endswith("/wa_phone_id/messages") and seen["json"] == {"messaging_product": "whatsapp", "recipient_type": "individual", "recipient": "IN.1", "type": "text", "text": {"body": "Hello"}}


# ---- the desk
def test_desk(tmp_path, monkeypatch, out):
    from streamlit.testing.v1 import AppTest
    import streamlit as st
    monkeypatch.setattr(shop, "FILE", tmp_path / "shop.db")
    for k in meta.NEEDED: monkeypatch.setenv(k, "x")
    monkeypatch.setattr(meta, "send", out)
    real = st.get_option
    monkeypatch.setattr(st, "get_option", lambda k: "localhost" if k == "server.address" else real(k))
    c = bot.connect()
    come(c, out, "Torn!", datetime.now())
    app = AppTest.from_file(str(ROOT / "desk.py"), default_timeout=30).run()
    assert not app.exception and app.metric[0].value == "1" and "Asha Sen" in app.toast[0].value          # the bell
    assert not app.run().toast                                                      # and it rings once
    [b for b in app.button if (b.key or "").startswith("c")][0].click().run()
    app.text_area[0].set_value("Sorry! Please bring it to the shop.")
    [b for b in app.button if b.label == "Send"][0].click().run()
    assert not app.exception and out.all[-1][1] == "Sorry! Please bring it to the shop." and app.text_area[0].value == ""
    [b for b in app.button if b.label.startswith("Finished")][0].click().run()
    assert chat(c)["mode"] == "bot"
    c.close()


def test_desk_stays_closed_for_others(tmp_path, monkeypatch):
    from streamlit.testing.v1 import AppTest
    monkeypatch.setattr(shop, "FILE", tmp_path / "shop.db")
    app = AppTest.from_file(str(ROOT / "desk.py"), default_timeout=30).run()
    assert app.error and not app.metric


def test_same_shop_file():
    base = ROOT.parent / "shop-base/shop.py"
    if not base.exists(): pytest.skip("only in the full repository")
    assert base.read_bytes() == (ROOT / "shop.py").read_bytes()
