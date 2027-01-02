"""The kit as a student uses it. The real model looks at the real sample video."""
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
    (kit / "my_focus.py").write_text(code, encoding="utf-8")
    return "".join("01"[bool(ok)] for _, ok, _ in check_me.results(kit, seed))


@pytest.mark.parametrize("seed", range(8))
def test_steps_5_and_6_are_right(kit, seed):
    assert bits(kit, FIVE, seed) == "1111110"
    assert bits(kit, STEP["6"], seed) == "1111111"


@pytest.mark.parametrize("a, b, box", [
    ("        told = True\n", "        pass\n", 3), ("start, told = None, False", "start = None", 4), ("> 2", "> 0", 4), ('"cell phone" in names', "len(names) > 0", 1), ("seconds > 5", "seconds > 1", 2), ("seconds > 5", "seconds > 99", 1)])
def test_a_mistake_is_found(kit, a, b, box):
    assert a in FIVE
    for seed in range(4):
        assert bits(kit, FIVE.replace(a, b), seed)[box] == "0"


@pytest.mark.parametrize("a, b", [("seconds > 5", "seconds > 10"), ("> 2", "> 3"), (', classes=[0, 67]', ""), ('"cell phone" in names', "67 in [int(n) for n in result.boxes.cls]")])
def test_another_way_is_right_too(kit, a, b):
    for seed in range(4):
        assert bits(kit, FIVE.replace(a, b), seed) == "1111110"


def test_clear_messages(kit):
    assert check_me.results(kit)[0][2].startswith("The file my_focus.py")
    (kit / "my_focus.py").write_text(FIVE.replace("now = time", "nw = time"))
    assert "line" in check_me.results(kit)[0][2] and "now" in check_me.results(kit)[0][2]
    (kit / "my_focus.py").write_text(FIVE.replace("        break\n", "        pass\n"))
    assert "does not stop" in check_me.results(kit)[0][2]
    r = subprocess.run([sys.executable, "-c", "from camera import Camera; Camera(7)"], cwd=kit, capture_output=True, text=True)
    assert "Close Zoom" in r.stderr
    r = subprocess.run([sys.executable, "-c", "from camera import Camera; Camera('no.mp4')"], cwd=kit, capture_output=True, text=True)
    assert "is not here" in r.stderr


REAL = '''
import sys, time, runpy
import camera, send
t0, log, real = None, [], camera.show
def show(p, text=""):
    global t0
    t0 = t0 or time.time()
    log.append(text)
    return real(p, text) and time.time() - t0 < 30
camera.show = show
send.send = lambda x: print("SENT", x)
runpy.run_path("my_focus.py", run_name="__main__")
print("TOP", max(int(x.split()[0]) for x in log))
'''


@pytest.mark.skipif(sys.platform == "linux" and not os.environ.get("DISPLAY"), reason="needs a screen")
@pytest.mark.parametrize("n", "35")
def test_the_real_model(kit, n):
    """Step 3 never comes to 5 seconds, step 5 sends one message in the first 30 seconds."""
    (kit / "my_focus.py").write_text(STEP[n])
    (kit / "real.py").write_text(REAL)
    r = subprocess.run([sys.executable, "real.py"], cwd=kit, capture_output=True, text=True, timeout=240)
    top = int(re.findall(r"TOP (\d+)", r.stdout)[0])
    print(top, r.stdout[-300:])
    assert (top <= 5 and "SENT" not in r.stdout) if n == "3" else (top >= 12 and r.stdout.count("SENT") == 1)


@pytest.mark.skipif(sys.platform == "linux" and not os.environ.get("DISPLAY"), reason="needs a screen")
def test_the_practice_phone(kit):
    pytest.importorskip("tkinter")
    r = subprocess.run([sys.executable, "practice_phone.py", "Put me down!"], cwd=kit, env={**os.environ, "PHONE_SECONDS": "1"}, timeout=30, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


def test_telegram_keeps_the_token(kit, capsys, monkeypatch):
    import requests
    import send
    def no(*a, **k): raise requests.ConnectionError("https://api.telegram.org/botSECRET/")
    monkeypatch.setattr(requests, "post", no)
    send.telegram("SECRET", "1", "hello")
    assert "SECRET" not in capsys.readouterr().out


def test_every_step_grows_from_the_one_before():
    assert sum(bool(x.strip()) for x in FIVE.splitlines()) == 23
    for a, b in zip("1234", "2345"):
        old, new = STEP[a].splitlines(), STEP[b].splitlines()
        assert sum(x not in new for x in old) <= 4
