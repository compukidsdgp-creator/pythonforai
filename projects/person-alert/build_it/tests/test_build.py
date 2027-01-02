"""The kit as a student uses it. The real model looks at the real sample video."""
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

import pytest

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT))
import check_me  # noqa: E402

STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in sorted((KIT / "steps").glob("step*.py"))}
FIVE = STEP["5"]
SCREEN = pytest.mark.skipif(sys.platform == "linux" and not os.environ.get("DISPLAY"), reason="needs a screen")


@pytest.fixture()
def kit(tmp_path):
    for f in KIT.iterdir():
        if f.is_file():
            shutil.copy(f, tmp_path)
    return tmp_path


def bits(kit, code, seed=1):
    (kit / "my_guard.py").write_text(code, encoding="utf-8")
    return "".join("01"[bool(ok)] for _, ok, _ in check_me.results(kit, seed))


@pytest.mark.parametrize("seed", range(8))
def test_steps_5_and_6_are_right(kit, seed):
    assert bits(kit, FIVE, seed) == "1111110"
    assert bits(kit, STEP["6"], seed) == "1111111"
    assert bits(kit, STEP["3"], seed)[3:5] == "00" and bits(kit, STEP["4"], seed)[4] == "0"


@pytest.mark.parametrize("a, b, box", [
    ("        last = now\n", ""  , 3), ("seen > 10", "people", 4), ("seen = 0\n    now", "pass\n    now", 1), ("classes=[0], ", "", 1), ("> 20", "> 2000", 5), (", name)\n        last", ")\n        last", 2),
    ("        result.save(name)\n", "", 2)])
def test_a_mistake_is_found(kit, a, b, box):
    assert a in FIVE
    for seed in range(4):
        assert bits(kit, FIVE.replace(a, b), seed)[box] == "0"


@pytest.mark.parametrize("a, b", [("> 20", "> 60"), ("seen > 10", "seen > 5"), ("seen > 10", "seen >= 20"), ('"photos/%H-%M-%S.jpg"', '"%d_%H%M%S.jpg"'), ("    if people:\n        seen = seen + 1\n    else:\n        seen = 0\n", "    seen = seen + 1 if people else 0\n")])
def test_another_way_is_right_too(kit, a, b):
    assert a in FIVE
    for seed in range(4):
        assert bits(kit, FIVE.replace(a, b), seed) == "1111110"


def test_another_night(kit):
    s = STEP["6"].replace("import time\n", "import time\nfrom datetime import datetime\n").replace("time.localtime().tm_hour", "datetime.now().hour")
    assert bits(kit, s) == "1111111"
    assert bits(kit, STEP["6"].replace(" or ", " and "))[6] == "0"
    assert "23:30" in check_me.results(kit)[1][2]


def test_clear_messages(kit):
    assert check_me.results(kit)[0][2].startswith("The file my_guard.py")
    (kit / "my_guard.py").write_text(FIVE.replace("now = time", "nw = time"))
    assert "line" in check_me.results(kit)[0][2] and "now" in check_me.results(kit)[0][2]
    (kit / "my_guard.py").write_text(FIVE.replace("        break\n", "        pass\n"))
    assert "does not stop" in check_me.results(kit)[0][2]
    for source, words in (("7", "Close Zoom"), ("'no.mp4'", "is not here"), ("'http://127.0.0.1:9/video'", "same Wi-Fi")):
        r = subprocess.run([sys.executable, "-c", f"from camera import Camera; Camera({source})"], cwd=kit, capture_output=True, text=True, timeout=90)
        assert words in r.stderr, r.stderr
    r = subprocess.run([sys.executable, "-c", "from send import send; send('x', 'no.jpg')"], cwd=kit, capture_output=True, text=True)
    assert "Save it first" in r.stderr


REAL = '''
import sys, time, runpy
import camera, send
t0 = None
def show(p, text=""):
    global t0
    t0 = t0 or time.time()
    return time.time() - t0 < float(sys.argv[1])
camera.show = show
send.send = lambda x, photo=None: print("SENT", round(time.time() - t0, 1), x, photo)
runpy.run_path("my_guard.py", run_name="__main__")
'''


def real(kit, code, seconds):
    (kit / "my_guard.py").write_text(code)
    (kit / "real.py").write_text(REAL)
    r = subprocess.run([sys.executable, "real.py", str(seconds)], cwd=kit, capture_output=True, text=True, timeout=240)
    print(r.stdout[-400:], r.stderr[-400:])
    return [x.split() for x in r.stdout.splitlines() if x.startswith("SENT")]


def box(photo):
    import cv2
    from ultralytics import YOLO
    b = YOLO(str(KIT / "yolo26s.pt") if (KIT / "yolo26s.pt").exists() else "yolo26s.pt")(cv2.imread(str(photo)), classes=[0], verbose=False)[0].boxes.xyxy.tolist()
    return max((y2 - y1 for _, y1, _, y2 in b), default=0)


def test_the_real_model(kit):
    """Step 3 floods, step 4 sends once, step 5 sends once, later, and the person is whole."""
    assert len(real(kit, STEP["3"], 16)) > 15
    four = real(kit, STEP["4"], 20)
    five = real(kit, FIVE, 20)
    assert len(four) == len(five) == 1 and float(five[0][1]) - float(four[0][1]) > .8
    assert box(kit / five[0][-1]) > 380


def test_a_phone_as_the_camera(kit):
    p = subprocess.Popen([sys.executable, "practice_camera.py"], cwd=kit, stdout=subprocess.PIPE, text=True)
    try:
        assert "is on" in p.stdout.readline()
        time.sleep(.5)
        assert len(real(kit, FIVE.replace('"door.mp4"', '"http://127.0.0.1:8080/video"'), 20)) == 1
    finally:
        p.kill()


@SCREEN
def test_the_practice_phone(kit):
    pytest.importorskip("tkinter")
    import cv2
    import numpy as np
    folder = kit / "फ़ोटो"
    folder.mkdir()
    cv2.imencode(".jpg", np.zeros((720, 1280, 3), np.uint8))[1].tofile(str(folder / "a.jpg"))
    (kit / "inbox.txt").write_text("".join(json.dumps(["18:42:10", "1 at the door", str(folder / "a.jpg")]) + "\n" for _ in range(6)), encoding="utf-8")
    r = subprocess.run([sys.executable, "practice_phone.py", str(kit / "inbox.txt")], cwd=kit, env={**os.environ, "PHONE_SECONDS": "2"}, timeout=40, capture_output=True, text=True)
    assert r.returncode == 0 and "6 messages" in r.stdout and not r.stderr, r.stderr


def test_telegram_keeps_the_token(kit, capsys, monkeypatch):
    import requests
    import send
    def no(*a, **k): raise requests.ConnectionError("https://api.telegram.org/botSECRET/")
    monkeypatch.setattr(requests, "post", no)
    send.telegram("SECRET", "1", "hello", b"x")
    assert "SECRET" not in capsys.readouterr().out
    got = []
    monkeypatch.setattr(requests, "post", lambda url, **k: got.append((url, k)) or type("R", (), dict(ok=True, status_code=200)))
    send.telegram("T", "1", "hello", b"x")
    assert got[0][0].endswith("/sendPhoto") and got[0][1]["data"]["caption"] == "hello" and got[0][1]["files"]["photo"][1] == b"x"


def test_every_step_grows_from_the_one_before():
    assert sum(bool(x.strip()) for x in FIVE.splitlines()) == 24
    for a, b in zip("1234", "2345"):
        old, new = STEP[a].splitlines(), STEP[b].splitlines()
        assert sum(x not in new for x in old) <= 1
    assert re.search(r"24 lines", (KIT / "READ_ME_FIRST.txt").read_text(encoding="utf-8"))
