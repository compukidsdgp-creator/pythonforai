"""Runs every step file the way a student does, with the real photos and a pretend sign."""
import subprocess
import sys
import types
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import check_me  # noqa: E402
import photo  # noqa: E402

STEPS = sorted((HERE / "steps").glob("step*.py"))


def run(name, monkeypatch, *choose, change=("", "")):
    shown, queue = [], list(choose)
    monkeypatch.setitem(sys.modules, "sign", types.SimpleNamespace(show=lambda *a: shown.append(a)))
    monkeypatch.setattr(photo, "choose", lambda: HERE / "photos" / queue.pop(0) if queue else sys.exit("Stopped"))
    code = next(s for s in STEPS if s.stem.startswith(name)).read_text(encoding="utf-8").replace(*change)
    try:
        exec(compile(code, name, "exec"), {})
    except SystemExit:
        pass
    return shown


def test_1_reads(monkeypatch, capsys):
    run("step1", monkeypatch)
    assert capsys.readouterr().out.startswith("upi://pay?pa=refund.desk@example")


def test_2_takes_apart(monkeypatch, capsys):
    run("step2", monkeypatch)
    assert capsys.readouterr().out == "Money goes to: refund.desk@example\nAmount: 4999\n"


def test_3_warns(monkeypatch):
    assert run("step3", monkeypatch) == [("red", "You will PAY Rs 4999", "to refund.desk@example")]


def test_4_is_fooled_by_the_sticker(monkeypatch):
    """The real mistake of the lesson: the name proves nothing."""
    assert run("step4", monkeypatch) == [("green", "This is my shop code", "asha.tea@example")]
    assert run("step4", monkeypatch, change=("shop_1", "shop_2")) == [("green", "This is my shop code", "quick.cash77@example")]


def test_5_compares_the_id(monkeypatch):
    assert run("step5", monkeypatch) == [("red", "You will PAY money", "to quick.cash77@example")]
    assert run("step5", monkeypatch, change=("shop_2", "shop_1"))[0][0] == "green"


@pytest.mark.parametrize("step,autopay", [("step6", "You will PAY Rs 999"), ("step7", "It can take money LATER")])
def test_6_and_7_any_photo(monkeypatch, step, autopay):
    shown = run(step, monkeypatch, "refund.png", "shop_1.png", "shop_2.png", "electricity.png", "lucky_offer.png")
    assert [s[0] for s in shown] == ["red", "green", "red", "yellow", "red"] and shown[-1][1] == autopay


@pytest.mark.parametrize("step,right", [("step1", 0), ("step3", 3), ("step4", 3), ("step5", 4), ("step6", 6), ("step7", 7)])
def test_check_me(step, right, capsys):
    file = next(s for s in STEPS if s.stem.startswith(step))
    check_me.main(file)
    assert f"  {right} of 7" in capsys.readouterr().out


def test_check_me_with_your_own_id(tmp_path, capsys):
    mine = tmp_path / "my_shield.py"
    mine.write_text(STEPS[-1].read_text(encoding="utf-8").replace("asha.tea@example", "my.shop@example"), encoding="utf-8")
    assert check_me.main(mine) == 0


def test_check_me_names_the_error(tmp_path, capsys):
    mine = tmp_path / "my_shield.py"
    mine.write_text('import photo\nprint("a"\n', encoding="utf-8")
    assert check_me.main(mine) == 1 and "cannot read line" in capsys.readouterr().out
    assert check_me.main(tmp_path / "none.py") == 1


def test_photos_like_a_phone(tmp_path):
    """Small, large, dark and a little turned, as a phone gives them."""
    import cv2
    for f in (HERE / "photos").glob("*.png"):
        im = cv2.imread(str(f))
        want = photo.read(f)
        for n, x in enumerate((cv2.resize(im, None, fx=.6, fy=.6), cv2.resize(im, None, fx=3, fy=3), cv2.convertScaleAbs(im, alpha=.45), cv2.warpAffine(im, cv2.getRotationMatrix2D((405, 600), 7, .85), (810, 1200)))):
            cv2.imwrite(str(tmp_path / "p.jpg"), x, [cv2.IMWRITE_JPEG_QUALITY, 80])
            assert photo.read(tmp_path / "p.jpg") == want, (f.name, n)


def test_no_code_is_not_a_crash(tmp_path):
    import cv2
    import numpy as np
    cv2.imwrite(str(tmp_path / "empty.png"), np.full((300, 300, 3), 200, np.uint8))
    assert photo.read(tmp_path / "empty.png").startswith("No QR code found")


def test_get_ready():
    r = subprocess.run([sys.executable, "get_ready.py"], cwd=HERE, capture_output=True, text=True)
    assert "All ready" in r.stdout or "tkinter is missing" in r.stdout


def test_siren_is_a_sound_file():
    pytest.importorskip("tkinter")
    import importlib.util
    spec = importlib.util.spec_from_file_location("real_sign", HERE / "sign.py")
    real = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(real)
    assert real._siren()[:4] == b"RIFF" and len(real._siren()) > 50000


def test_the_challenge_in_hindi(tmp_path):
    mine = tmp_path / "my_shield.py"
    mine.write_text(STEPS[-1].read_text(encoding="utf-8").replace("It can take money LATER", "पैसे बाद में कटेंगे"), encoding="utf-8")
    assert check_me.main(mine) == 0
