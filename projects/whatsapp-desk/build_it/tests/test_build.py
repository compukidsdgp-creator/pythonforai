"""Runs the step files like the student does, makes the usual mistakes, and knocks at the official door with messages in Meta's published format."""
import hashlib
import hmac
import json
import os
import py_compile
import threading
import time
import types
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

import pytest

import ai
import check_me
import whatsapp

HERE = Path(__file__).resolve().parents[1]
STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in (HERE / "steps").glob("step*.py")}
right = lambda r: [bool(ok) for _, ok, _ in r]
first = lambda r: next(h for _, ok, h in r if not ok)


def box(tmp_path, code):
    (tmp_path / "my_bot.py").write_text(code, encoding="utf-8")
    return check_me.results(tmp_path)


def test_every_step_brings_more(tmp_path):
    want = {"1": [1, 0, 0, 0, 0, 0, 0], "2": [1, 0, 0, 0, 0, 0, 0], "3": [1, 1, 1, 0, 0, 0, 0], "4": [1, 1, 1, 1, 1, 0, 0], "5": [1, 1, 1, 1, 1, 1, 0], "6": [1] * 7}
    for n, w in want.items():
        assert right(box(tmp_path, STEP[n])) == [bool(x) for x in w], n


@pytest.mark.parametrize("a, b, words", [
    ("import ai\n", "", "name 'ai' is not defined"), ("from send import send\n", "", "name 'send' is not defined"), ("text.lower() for", "text for", ".lower()"), ("return ANSWERS[title]", "return title", "ANSWERS[...]"),
    ("QUIET.add(who)", "pass", "QUIET.add"), ("{who} now", "now", "Call {who}"), ("def reply(who, text):", "def reply(who, text)", "SyntaxError"), ("        return None\n", "        pass\n", "return None")])
def test_the_hint_names_the_mistake(tmp_path, a, b, words):
    assert a in STEP["5"]
    r = box(tmp_path, STEP["5"].replace(a, b, 1))
    assert not all(right(r)[:6]) and words in first(r), r


def test_wrong_order_is_seen(tmp_path):
    """The AI before the complaint: the mistake of the video."""
    code = STEP["5"]
    t = code[code.index("    if any(word"):code.index("    title = ai.pick")]
    p = code[code.index("    title = ai.pick"):code.index('    return "A person from the shop will answer')]
    assert "The AI was asked" in first(box(tmp_path, code.replace(t, "").replace(p, p + t)))


def test_pick_gives_a_title_or_none(monkeypatch):
    said = []

    class R:
        status_code = 200
        raise_for_status = staticmethod(lambda: None)
        json = staticmethod(lambda: {"message": {"content": said[-1]}})
    monkeypatch.setattr(ai.requests, "post", lambda *a, **k: R)
    for n, want in ((1, "a"), (2, "b"), (0, None), (3, None), (-1, None)):
        said.append(json.dumps({"answer": n}))
        assert ai.pick("x", {"a": "1", "b": "2"}) == want


def meta(text="Sunday ko khula hai?", mid="wamid.1", when=None):
    return json.dumps({"object": "whatsapp_business_account", "entry": [{"id": "1", "changes": [{"field": "messages", "value": {"messaging_product": "whatsapp", "metadata": {"display_phone_number": "15550000000", "phone_number_id": "1"},
        "contacts": [{"profile": {"name": "Asha"}, "wa_id": "15550001111"}], "messages": [{"from": "15550001111", "id": mid, "timestamp": str(int(when or time.time())), "type": "text", "text": {"body": text}}]}}]}]}).encode()


@pytest.fixture
def door(monkeypatch):
    for k, v in dict(WA_TOKEN="t", WA_PHONE_ID="1", WA_APP_SECRET="secret", WA_VERIFY="mango").items():
        monkeypatch.setenv(k, v)
    whatsapp.seen.clear()
    while not whatsapp.jobs.empty():
        whatsapp.jobs.get()
    s = ThreadingHTTPServer(("127.0.0.1", 0), whatsapp.Door)
    threading.Thread(target=s.serve_forever, daemon=True).start()

    def knock(body=None, seal=None, path="/webhook"):
        r = urllib.request.Request(f"http://127.0.0.1:{s.server_port}{path}", data=body, headers={"X-Hub-Signature-256": seal} if seal else {})
        try:
            with urllib.request.urlopen(r, timeout=5) as a:
                return a.status, a.read()
        except urllib.error.HTTPError as e:
            return e.code, b""
    yield knock
    s.shutdown()


def test_the_door(door, monkeypatch):
    seal = lambda b: "sha256=" + hmac.new(b"secret", b, hashlib.sha256).hexdigest()
    assert door(path="/webhook?hub.mode=subscribe&hub.verify_token=mango&hub.challenge=123") == (200, b"123")
    assert door(path="/webhook?hub.mode=subscribe&hub.verify_token=wrong&hub.challenge=123")[0] == 403
    b = meta()
    assert door(b)[0] == 403 and door(b, "sha256=00")[0] == 403 and whatsapp.jobs.empty()
    assert [door(b, seal(b))[0] for _ in range(3)] == [200] * 3
    time.sleep(.2)
    assert whatsapp.jobs.qsize() == 1
    job = whatsapp.jobs.get()
    sent = []
    monkeypatch.setitem(__import__("sys").modules, "my_bot", types.SimpleNamespace(reply=lambda who, text: None if text == "stop" else f"{who}: {text}"))
    whatsapp.answer(*job, out=lambda *a: sent.append(a))
    whatsapp.answer("1", "A", "stop", time.time(), out=lambda *a: sent.append(a))
    whatsapp.answer("1", "A", "old", time.time() - 90000, out=lambda *a: sent.append(a))
    assert sent == [("15550001111", "Asha 15550001111: Sunday ko khula hai?")]
    for bad in (b"{}", b"[]", b"not json", json.dumps({"entry": [{"changes": [{"value": {"statuses": [{"id": "x", "status": "read"}]}}]}]}).encode()):
        assert door(bad, seal(bad))[0] == 200


def test_files():
    for f in HERE.glob("*.py"):
        py_compile.compile(str(f), doraise=True)
    assert len([x for x in STEP["5"].splitlines() if x.strip()]) <= 25


def test_a_photo_rings_the_phone(monkeypatch):
    rung, sent = [], []
    monkeypatch.setattr(whatsapp, "ring", rung.append)
    m = json.loads(meta())
    m["entry"][0]["changes"][0]["value"]["messages"][0].update(type="image", image={"id": "7"})
    (job,) = whatsapp.read(m)
    whatsapp.answer(*job[1:], out=lambda *a: sent.append(a))
    assert not sent and len(rung) == 1 and "Asha" in rung[0]
