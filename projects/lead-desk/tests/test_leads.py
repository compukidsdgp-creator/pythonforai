import json
import sys
import threading
from datetime import date, timedelta
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import leads
import mail
import practice
import remind
import shop


@pytest.fixture
def desk(tmp_path, monkeypatch):
    f = tmp_path / "shop.db"
    monkeypatch.setattr(shop, "FILE", f)
    monkeypatch.setattr(mail, "HERE", tmp_path)
    monkeypatch.setattr(leads, "think", lambda m: ("hot", "wants to buy"))
    con = leads.connect()
    yield con
    con.close()


ASHA = ("Asha Sen", "98765 43210", "asha@example.com", "5 cotton kurta chahiye, 20 February", "instagram")
box = lambda p: sorted(p.glob("outbox/*.eml"))


def wait(con):
    with leads.busy:
        pass
    leads.sort_waiting()


def test_the_whole_way(desk, tmp_path):
    n, said, took = leads.receive(desk, *ASHA)
    wait(desk)
    e = leads.board(desk)[0]
    assert said == "practice" and e["heat"] == "hot" and e["source"] == "instagram" and e["phone"] == "9876543210" and e["reply"] == "sent"
    text = box(tmp_path)[0].read_text()
    assert "Namaste Asha," in text and "kurta" not in text and "Auto-Submitted: auto-replied" in text
    assert [a["kind"] for a in desk.execute("SELECT kind FROM activities ORDER BY id")] == ["enquiry", "sorted"]
    assert desk.execute("SELECT words FROM consents").fetchone()[0] == leads.PERMISSION


def test_the_reply_does_not_wait_for_the_ai(desk, monkeypatch, tmp_path):
    go = threading.Event()
    monkeypatch.setattr(leads, "think", lambda m: (go.wait(20), ("warm", "x"))[1])
    n, said, took = leads.receive(desk, *ASHA)
    assert said == "practice" and len(box(tmp_path)) == 1 and leads.board(desk)[0]["heat"] == "new"          # the mail is out, the AI still thinks
    go.set()
    wait(desk)
    assert leads.board(desk)[0]["heat"] == "warm"


def test_double_click_is_one_enquiry_and_one_mail(desk, tmp_path):
    out = []

    def click():
        c = leads.connect()
        out.append(leads.receive(c, *ASHA)[1])
        c.close()
    T = [threading.Thread(target=click) for _ in range(6)]
    [t.start() for t in T], [t.join() for t in T]
    assert sorted(out) == ["already here"] * 5 + ["practice"] and len(box(tmp_path)) == 1 and len(leads.board(desk)) == 1


def test_no_ai_no_problem(desk, monkeypatch):
    def broken(m):
        raise leads.requests.exceptions.ConnectionError()
    monkeypatch.setattr(leads, "think", broken)
    leads.receive(desk, *ASHA)
    wait(desk)
    assert leads.board(desk)[0]["heat"] == "new" and leads.due(desk) and desk.execute("SELECT count(*) FROM job_log WHERE job = 'sort' AND ok = 0").fetchone()[0] >= 1


def test_mail_server_down_keeps_the_enquiry(desk, monkeypatch):
    def broken(*a, **k):
        raise OSError("no network")
    monkeypatch.setattr(mail, "send", broken)
    assert leads.receive(desk, *ASHA)[1] == "failed"
    assert leads.board(desk)[0]["reply"] == "failed"


def test_the_form_cannot_be_used_for_spam(desk, tmp_path, monkeypatch):
    for i in range(6):
        leads.receive(desk, "Buy http://bad.example now", None, "victim@example.com", f"offer {i}")
    assert len(box(tmp_path)) == 3
    monkeypatch.setattr(leads, "PER_DAY", 5)
    for i in range(9):
        leads.receive(desk, "X", None, f"victim+{i}@example.com", "offer")
    assert len(box(tmp_path)) == 5
    assert all("http" not in f.read_text() and "offer" not in f.read_text() for f in box(tmp_path))


@pytest.mark.parametrize("name,hello", [("Asha Sen", "Namaste Asha,"), ("आशा सेन", "Namaste आशा,"), ("प्रिया", "Namaste प्रिया,"), ("मीरा दास", "Namaste मीरा,"), ("<b>x</b>", "Namaste,"), ("http://bad.example", "Namaste http,"), ("", "Namaste,"), ("A" * 60, "Namaste " + "A" * 20 + ",")])
def test_greeting(name, hello):
    assert leads.reply_text(name).startswith(hello)


@pytest.mark.parametrize("args,words", [(("", "9876543210", "", "need a shirt", True), "name"), (("Asha", "", "", "need a shirt", True), "mobile number or an email"), (("Asha", "123", "", "need a shirt", True), "10 digits"),
                                        (("Asha", "", "asha@", "need a shirt", True), "email address"), (("Asha", "9876543210", "", " ", True), "what you need"), (("Asha", "9876543210", "", "need a shirt", False), "allow")])
def test_form_mistakes(args, words):
    bad = leads.check(*args)
    assert len(bad) == 1 and words in bad[0]
    assert leads.check("Asha", "9876543210", "", "need a shirt", True) == []


def test_a_person_wins_over_the_ai(desk):
    n, _ = leads.save(desk, *ASHA)
    assert leads.set_heat(desk, n, "cold", "person") and not leads.set_heat(desk, n, "hot", "ai")
    e = leads.board(desk)[0]
    assert (e["heat"], e["heat_by"], e["follow_up"]) == ("cold", "person", str(date.today() + timedelta(days=7)))


def test_the_ai_keeps_the_day_of_a_person(desk):
    n, _ = leads.save(desk, *ASHA)
    leads.follow_up(desk, n, "2027-01-15")
    assert leads.set_heat(desk, n, "hot", "ai") and leads.board(desk)[0]["follow_up"] == "2027-01-15"


def test_a_stranger_gets_nothing_of_her(desk, tmp_path):
    leads.receive(desk, "Mallory", "9876543210", "mallory@example.com", "hello there")
    leads.receive(desk, *ASHA)
    to = [f.read_text().split("To: ")[1].split("\n")[0] for f in box(tmp_path)]
    assert sorted(to) == ["asha@example.com", "mallory@example.com"] and {e["name"] for e in leads.board(desk)} == {"Mallory", "Asha Sen"}
    assert desk.execute("SELECT count(DISTINCT customer_id) FROM enquiries").fetchone()[0] == 2


def test_thirty_at_once_stay_under_the_limit(desk, tmp_path):
    def one(i):
        c = leads.connect()
        leads.receive(c, "X", None, "victim@example.com", f"text {i}")
        c.close()
    T = [threading.Thread(target=one, args=(i,)) for i in range(30)]
    [t.start() for t in T], [t.join() for t in T]
    assert len(box(tmp_path)) == 3 and len(leads.board(desk)) == 30


def test_one_strange_answer_does_not_stop_the_others(desk, monkeypatch):
    def think(m):
        if "odd" in m:
            raise ValueError("strange")
        return "warm", "x"
    monkeypatch.setattr(leads, "think", think)
    for m in ("odd one", "second", "third"):
        leads.save(desk, "A", None, "a@example.com", m)
    leads.sort_waiting()
    assert [e["heat"] for e in leads.board(desk)] == ["new", "warm", "warm"] and leads.sort_waiting() == 0


def test_a_reply_that_hangs_is_shown(desk, monkeypatch):
    n, _, _ = leads.receive(desk, *ASHA)
    with desk:
        desk.execute("UPDATE messages SET status = 'approved', created = '2026-01-01T10:00:00'")
    assert leads.board(desk)[0]["reply"] == "failed"


def test_morning_list_with_hindi_on_an_old_terminal(desk, tmp_path, monkeypatch):
    import io
    leads.save(desk, "आशा", None, "asha@example.com", "पाँच कुर्ते")
    monkeypatch.setattr(sys, "stdout", io.TextIOWrapper(io.BytesIO(), encoding="cp1252"))
    remind.main()
    assert len(box(tmp_path)) == 1


def test_order_due_and_done(desk):
    ids = [leads.save(desk, *practice.person(i), t, s)[0] for i, (t, s, _) in enumerate(practice.LEADS[:4])]
    for n, h in zip(ids, ("cold", "warm", "hot")):
        leads.set_heat(desk, n, h, "ai")
    assert [e["heat"] for e in leads.board(desk)] == ["new", "hot", "warm", "cold"] and [e["heat"] for e in leads.due(desk)] == ["new", "hot"]
    assert len(leads.due(desk, date.today() + timedelta(days=2))) == 3
    leads.done(desk, ids[2], "bought")
    assert len(leads.board(desk)) == 3
    leads.follow_up(desk, ids[0], date.today())
    assert "[cold]" in remind.text(leads.due(desk))


def test_sources(desk):
    for i, (t, s, h) in enumerate(practice.LEADS):
        n, _ = leads.save(desk, *practice.person(i), t, s)
        leads.set_heat(desk, n, h, "ai")
    s = leads.by_source(desk)
    assert sum(n for n, _ in s.values()) == 30 and sum(h for _, h in s.values()) == 10 and list(s)[0] in ("Website", "Instagram")
    n, _ = leads.save(desk, "X", "9876543210", None, "hello there", "<script>")
    assert desk.execute("SELECT source FROM enquiries WHERE id = ?", (n,)).fetchone()[0] == "website"


def test_strange_ai_answers(monkeypatch):
    class R:
        def __init__(self, t): self.t = t
        def raise_for_status(self): pass
        def json(self): return {"message": {"content": self.t}}
    monkeypatch.setattr(leads.requests, "post", lambda *a, **k: R('{"heat": "warm", "why": "asks the price"}'))
    assert leads.think("price?") == ("warm", "asks the price")
    for bad in ("hello", '{"heat": "lava", "why": ""}', "{}"):
        monkeypatch.setattr(leads.requests, "post", lambda *a, bad=bad, **k: R(bad))
        with pytest.raises((ValueError, KeyError)):
            leads.think("x")


def test_real_mail_server(desk, tmp_path):
    smtpd = pytest.importorskip("aiosmtpd.controller")
    got = []

    class Box:
        async def handle_DATA(self, server, session, envelope):
            got.append(envelope)
            return "250 OK"
    c = smtpd.Controller(Box(), hostname="127.0.0.1", port=0)
    import socket
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        c.port = s.getsockname()[1]
    c.start()
    (tmp_path / "secrets.toml").write_text(f'[mail]\naddress = "shop@example.com"\nserver = "127.0.0.1"\nport = {c.port}\ntls = false\n')
    assert leads.receive(desk, *ASHA)[1] == "sent"
    c.stop()
    assert got[0].rcpt_tos == ["asha@example.com"] and b"Namaste Asha" in got[0].content


def test_pages_open(desk, monkeypatch):
    T = pytest.importorskip("streamlit.testing.v1").AppTest
    at = T.from_file(str(ROOT / "form.py"), default_timeout=30).run()
    at.text_input[0].input("Asha"); at.text_input[1].input("9876543210"); at.text_area[0].input("5 kurta for Friday"); at.checkbox[0].check()
    at.button[0].click().run()
    assert not at.exception and "We have your enquiry" in at.success[0].value
    wait(desk)
    assert "only for this computer" in T.from_file(str(ROOT / "board.py"), default_timeout=30).run().error[0].value
    import streamlit
    monkeypatch.setattr(streamlit, "get_option", lambda k, real=streamlit.get_option: "localhost" if k == "server.address" else real(k))
    b = T.from_file(str(ROOT / "board.py"), default_timeout=30).run()
    assert not b.exception and b.metric[1].value == "1" and any("5 kurta" in t.value for t in b.text)
    b.button[0].click().run()
    assert not b.exception and not leads.board(desk)


def test_practice_people_are_invented():
    assert len(practice.LEADS) == 30 and all(t is None and e.endswith("@example.com") for _, t, e in map(practice.person, range(30)))


def test_numbers_of_the_video():
    """The recorded real run: the words of the video must match it."""
    d = json.loads((ROOT / "tests/real_run.json").read_text(encoding="utf-8"))
    s = d["sorted"]
    assert [x["text"] for x in s] == [t for t, _, _ in practice.LEADS] and [x["ours"] for x in s] == [h for _, _, h in practice.LEADS]
    assert sum(x["ai"] == x["ours"] for x in s) == 25 and all((x["ai"] == "hot") == (x["ours"] == "hot") for x in s)
    first, late = [[r["mail_s"] for r in d["replies"] if r["order"] == o] for o in ("reply first", "AI first")]
    assert max(first) <= .1 and min(late) > 3.4 and all(r["mails"] == r["enquiries"] == 1 and r["source"] == "instagram" for r in d["replies"])


def test_a_new_client_is_one_file(tmp_path):
    """The shop's name, the reply and the rules of the AI come from client.toml next to shop.db."""
    import os, subprocess
    (tmp_path / "client.toml").write_text('shop = "Demo Mithai Ghar"\nkind = "sweet shop"\ngoods = "sweets"\nreply = "Hello {name}, {shop} here."', encoding="utf-8-sig")
    code = "import leads, shop; print(shop.SHOP, '|', leads.reply_text('Asha Sen'), '|', 'sweet shop' in leads.RULES and 'about sweets' in leads.RULES)"
    r = subprocess.run([sys.executable, "-c", code], cwd=ROOT, env={**os.environ, "SHOP_DB": str(tmp_path / "shop.db")}, capture_output=True, text=True)
    assert r.stdout.strip() == "Demo Mithai Ghar | Hello Asha, Demo Mithai Ghar here. | True", r.stderr


def test_the_file_in_the_project_says_the_same_as_the_program():
    import tomllib
    c = tomllib.loads((ROOT / "client.toml").read_text(encoding="utf-8"))
    assert c["reply"].strip() == leads.REPLY.strip() and leads.RULES.startswith("You sort enquiries of a clothing shop.") and "not about clothes." in leads.RULES
