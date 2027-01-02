"""The kit as a student uses it."""
import os
import re
import shutil
import subprocess
import sys
import time
import types
from pathlib import Path

import pytest
import requests

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT))
import check_me  # noqa: E402

STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in sorted((KIT / "steps").glob("step*.py"))}
FIVE = STEP["5"]


@pytest.fixture()
def kit(tmp_path):
    for f in KIT.iterdir():
        if f.is_file():
            shutil.copy(f, tmp_path)
    return tmp_path


def bits(kit, code, seed=1):
    (kit / "my_watch.py").write_text(code, encoding="utf-8")
    return "".join("01"[bool(ok)] for _, ok, _ in check_me.results(kit, seed))


@pytest.mark.parametrize("seed", range(5))
def test_steps_5_and_6_are_right(kit, seed):
    assert bits(kit, FIVE, seed) == "1111110" and bits(kit, STEP["6"], seed) == "1111111"


@pytest.mark.parametrize("a, b, box", [
    (' and site["words"] in page.text', "", 2), ("except requests.RequestException:", "except KeyError:", 3), ("    if name not in before:\n        send", "    if True:\n        send", 5),
    ('memory.write_text("\\n".join(bad))', "", 5), ("if not fine:", "if True:", 1), ("memory.write_text", "    memory.write_text", 5), ("    if name not in before:\n        send", "    if not before:\n        send", 4)])
def test_a_mistake_is_found(kit, a, b, box):
    assert a in FIVE
    for seed in range(3):
        assert bits(kit, FIVE.replace(a, b), seed)[box] == "0"


@pytest.mark.parametrize("a, b", [
    ("page.ok and ", "page.status_code == 200 and "), ("requests.RequestException", "Exception"), ('f"Problem: {name}"', 'name + " has a problem"'),
    ('open("sites.csv", encoding="utf-8")', 'Path("sites.csv").open()')])
def test_another_way_is_right_too(kit, a, b):
    assert a in FIVE and bits(kit, FIVE.replace(a, b)) == "1111110"


def test_clear_messages(kit):
    assert check_me.results(kit)[0][2].startswith("The file my_watch.py")
    bits(kit, FIVE.replace("bad = []", "bd = []"))
    assert "line" in check_me.results(kit)[0][2]
    assert "No message" in check_me.results(kit)[1][2] if bits(kit, STEP["4"]) else 1


SEND = '''
import sys, types
m = types.ModuleType("send"); m.send = lambda t: print("SENT", t); sys.modules["send"] = m
import runpy; runpy.run_path("my_watch.py", run_name="__main__")
'''


def real(kit, code):
    (kit / "my_watch.py").write_text(code)
    (kit / "real.py").write_text(SEND)
    return subprocess.run([sys.executable, "real.py"], cwd=kit, capture_output=True, text=True, timeout=60)


def test_the_practice_internet(kit):
    """The same story as in the video, with real requests to the practice websites."""
    pytest.importorskip("tkinter")
    import practice_web as w
    s = w.start()
    try:
        assert real(kit, STEP["1"]).stdout.strip() == "200"
        w.state["shop"] = "For sale"
        assert real(kit, STEP["2"]).stdout.split() == ["Shop", "200", "School", "200", "Blog", "200"]
        assert real(kit, STEP["3"]).stdout.split() == ["Shop", "PROBLEM", "School", "fine", "Blog", "fine"]
        w.state["school"] = "No answer"
        r = real(kit, STEP["3"])
        assert "Blog" not in r.stdout and "ConnectionError" in r.stderr
        assert real(kit, STEP["4"]).stdout.split() == ["Shop", "PROBLEM", "School", "PROBLEM", "Blog", "fine"]
        assert real(kit, FIVE).stdout.count("SENT") == 2 and real(kit, FIVE).stdout.count("SENT") == 0
        w.state["shop"] = "Fine"
        assert "SENT Fine again: Shop" in real(kit, STEP["6"]).stdout
        assert requests.get("http://127.0.0.1:8000/nothing", timeout=5).status_code == 404
    finally:
        s.shutdown()
        s.server_close()
        w.state.update(dict.fromkeys(w.state, "Fine"))


SCREEN = pytest.mark.skipif(sys.platform == "linux" and not os.environ.get("DISPLAY"), reason="needs a screen")


@SCREEN
def test_the_windows(kit):
    r = subprocess.run([sys.executable, "practice_web.py"], cwd=kit, env={**os.environ, "WEB_SECONDS": "1"}, timeout=40, capture_output=True, text=True)
    assert r.returncode == 0 and "is on" in r.stdout and not r.stderr, r.stderr
    (kit / "inbox.txt").write_text('["6:07", "Problem: Shop"]\n["6:07", "Problem: School"]\n')
    r = subprocess.run([sys.executable, "practice_phone.py", str(kit / "inbox.txt")], cwd=kit, env={**os.environ, "PHONE_SECONDS": "2"}, timeout=40, capture_output=True, text=True)
    assert r.returncode == 0 and "2 messages" in r.stdout and not r.stderr, r.stderr


def answer(code, **k):
    return types.SimpleNamespace(ok=code < 400, status_code=code, headers={"Date": "Sat, 02 Jan 2027 10:00:00 GMT"}, **k)


def test_the_bell(monkeypatch):
    import ring
    sent = []
    monkeypatch.setattr(ring.requests, "post", lambda u, **k: sent.append((u, k)) or answer(204))
    monkeypatch.setattr(ring.requests, "get", lambda u, **k: types.SimpleNamespace(json=lambda: {"workflow_runs": [{"created_at": "2027-01-02T10:00:01Z"}]}))
    assert ring.ring("asha/night", "TOKEN") < 5
    assert sent[0][0] == "https://api.github.com/repos/asha/night/actions/workflows/night.yml/dispatches" and sent[0][1]["json"] == {"ref": "main"}
    for code, words in ring.WHY.items():
        monkeypatch.setattr(ring.requests, "post", lambda u, code=code, **k: answer(code))
        with pytest.raises(SystemExit) as e:
            ring.ring("asha/night", "TOKEN")
        assert words in str(e.value) and "TOKEN" not in str(e.value)
    l = ring.line("asha/night")
    assert "YOUR_TOKEN" in l and l.startswith("curl -X POST") and """-d '{"ref":"main"}'""" in l


def test_the_line_never_holds_a_token(kit):
    r = subprocess.run([sys.executable, "ring.py", "asha/night", "--line"], cwd=kit, env={**os.environ, "GH_TOKEN": "SECRET"}, capture_output=True, text=True)
    assert r.returncode == 0 and "SECRET" not in r.stdout + r.stderr and "asha/night" in r.stdout


def test_github_file():
    y = (KIT / "night.yml").read_text()
    for x in ("workflow_dispatch:", "timeout-minutes: 10", "contents: write", "group: night-watch", "python my_watch.py", "git add yesterday.txt"):
        assert x in y
    assert "schedule" not in y


@pytest.mark.parametrize("a, b, box, words", [("from send import send\n", "", 1, "send"), ('f"Problem', '"Problem', 2, "Is the f there"), ("fine = False", "fine = false", 3, "false"), ("name not in before", "name in before", 2, "not in before"), ("except requests.RequestException:", "except KeyError:", 3, "Put try")])
def test_the_hint_names_the_real_reason(kit, a, b, box, words):
    bits(kit, FIVE.replace(a, b))
    assert words in check_me.results(kit, 1)[box][2]


def test_send_on_github_without_secrets_is_a_red_cross(kit):
    r = subprocess.run([sys.executable, "send.py", "x"], cwd=kit, env={**{k: v for k, v in os.environ.items() if k not in ("BOT_TOKEN", "CHAT_ID")}, "GITHUB_ACTIONS": "true"}, capture_output=True, text=True)
    assert r.returncode and "Secrets" in r.stderr


def test_sizes():
    assert sum(bool(x.strip()) for x in FIVE.splitlines()) == 20
    assert re.search("20 lines", (KIT / "READ_ME_FIRST.txt").read_text(encoding="utf-8"))
