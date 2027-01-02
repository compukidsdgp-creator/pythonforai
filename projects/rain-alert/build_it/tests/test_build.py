"""The kit as a student uses it. test_the_real_service asks the real weather service (on GitHub)."""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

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
    (kit / "my_rain.py").write_text(code, encoding="utf-8")
    return "".join("01"[bool(ok)] for _, ok, _ in check_me.results(kit, seed))


@pytest.mark.parametrize("seed", range(10))
def test_steps_5_and_6_are_right(kit, seed):
    assert bits(kit, FIVE, seed) == "1111110"
    assert bits(kit, STEP["6"], seed) == "1111111"


@pytest.mark.parametrize("a, b, box", [
    ('question["timezone"] = "auto"\n', "", 1), (" and hour.startswith(today)", "", 2), ("hour > now and ", "", 2), (">= 60", "> 60", 5), (">= 60", ">= 50", 5), ("wet[0]", "wet[-1]", 3)])
def test_a_mistake_is_found(kit, a, b, box):
    assert a in FIVE
    for seed in range(5):
        assert bits(kit, FIVE.replace(a, b), seed)[box] == "0"


@pytest.mark.parametrize("a, b", [('"auto"', '"Asia/Kolkata"'), ("hour.startswith(today)", "hour[:10] == today"), ("hour[11:]", 'hour[11:13] + ":00"'), ("chance >= 60", "chance > 59")])
def test_another_way_is_right_too(kit, a, b):
    for seed in range(5):
        assert bits(kit, FIVE.replace(a, b), seed) == "1111110"


def test_clear_messages(kit):
    assert check_me.results(kit)[0][2].startswith("The file my_rain.py")
    bits(kit, FIVE.replace('now = data', 'nw = data'))
    assert "line" in check_me.results(kit)[0][2]


def test_send(kit, monkeypatch, capsys):
    import requests
    import send
    def no(*a, **k): raise requests.ConnectionError("https://api.telegram.org/botSECRET/")
    monkeypatch.setattr(requests, "post", no)
    monkeypatch.setenv("BOT_TOKEN", "SECRET"), monkeypatch.setenv("CHAT_ID", "1")
    assert send.send("hello") == "Telegram"
    assert "SECRET" not in capsys.readouterr().out
    monkeypatch.delenv("BOT_TOKEN"), monkeypatch.setenv("GITHUB_ACTIONS", "true")
    with pytest.raises(SystemExit, match="Secrets"):
        send.send("hello")


@pytest.mark.skipif(sys.platform == "linux" and not os.environ.get("DISPLAY"), reason="needs a screen")
def test_the_practice_phone(kit):
    pytest.importorskip("tkinter")
    r = subprocess.run([sys.executable, "practice_phone.py", "Take an umbrella!"], cwd=kit, env={**os.environ, "PHONE_SECONDS": "1"}, timeout=30, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


@pytest.mark.skipif(not os.environ.get("REAL_WEATHER"), reason="only with REAL_WEATHER=1")
def test_the_real_service(kit):
    """Step 2 gives the time of London, step 3 the time of the city, and step 5 runs for five cities."""
    when = {}
    for n in "23":
        (kit / "my_rain.py").write_text(STEP[n])
        out = subprocess.run([sys.executable, "my_rain.py"], cwd=kit, capture_output=True, text=True, timeout=60)
        when[n] = int(re.search(r"T(\d\d):(\d\d)", out.stdout)[1]) * 60 + int(re.search(r"T(\d\d):(\d\d)", out.stdout)[2])
    assert (when["3"] - when["2"]) % 1440 in range(315, 346), when
    for city in ("Kolkata", "Durgapur", "Mumbai", "Singapore", "London"):
        (kit / "my_rain.py").write_text(FIVE.replace("Kolkata", city).replace("from send import send", "send = lambda x: print('SENT', x)"))
        r = subprocess.run([sys.executable, "my_rain.py"], cwd=kit, capture_output=True, text=True, timeout=60)
        print(r.stdout)
        assert r.returncode == 0 and ("SENT" in r.stdout or "No rain today" in r.stdout), r.stderr


def test_every_step_grows_from_the_one_before():
    assert sum(bool(x.strip()) for x in FIVE.splitlines()) == 20
    for a, b in zip("1234", "2345"):
        old, new = STEP[a].splitlines(), STEP[b].splitlines()
        assert sum(x not in new for x in old) <= 1
