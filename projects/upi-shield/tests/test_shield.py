import sys
from pathlib import Path

import cv2
import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import make_samples
from money_check import check, load
from qr_check import explain, parse, read_qr

S = ROOT / "samples"
make_samples.main()
look = lambda name, mine="": explain(read_qr(S / f"{name}.png"), mine)


@pytest.mark.parametrize("name", make_samples.CODES)
def test_every_code_is_read_back(name): assert read_qr(S / f"{name}.png") == make_samples.CODES[name]


def photo(name, angle=0, blur=0, tilt=0, size=1.0, dark=1.0):
    """A clean code made to look like a phone photo."""
    im = cv2.copyMakeBorder(cv2.imread(str(S / f"{name}.png")), 90, 90, 90, 90, cv2.BORDER_CONSTANT, value=(196, 205, 214)); h, w = im.shape[:2]
    im = cv2.warpAffine(im, cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1), (w, h), borderValue=(196, 205, 214))
    if tilt: im = cv2.warpPerspective(im, cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32([[w * tilt, h * tilt], [w, 0], [w, h], [0, h * (1 - tilt / 2)]])), (w, h), borderValue=(196, 205, 214))
    if blur: im = cv2.GaussianBlur(im, (blur, blur), 0)
    return cv2.resize((im * dark).astype(np.uint8), None, fx=size, fy=size)


@pytest.mark.parametrize("kind", [dict(angle=12), dict(angle=-25), dict(blur=5), dict(tilt=.08), dict(size=.6), dict(dark=.55), dict(angle=8, blur=3, tilt=.05, dark=.7)])
def test_photos_are_read(kind, tmp_path):
    f = tmp_path / "p.jpg"; cv2.imwrite(str(f), photo("refund", **kind)); assert "refund.desk@example" in read_qr(f)


def test_216_photos_are_read():
    kinds = [dict(angle=a, blur=b, tilt=t, dark=d) for a in (0, 8, -20, 45) for b in (0, 3, 7) for t in (0, .05, .1) for d in (1, .6)]
    ok = [read_qr(cv2.imencode(".png", photo(n, **k))[1].tobytes()) == make_samples.CODES[n] for n in ("refund", "shop_real", "autopay") for k in kinds]
    assert len(ok) == 216 and all(ok)


def test_scan_to_receive_is_a_payment():
    colour, head, facts = look("refund"); assert colour == "red" and head == "You will PAY Rs 4,999.00. You will not receive anything" and any("receive your refund" in f for f in facts)


def test_code_without_amount(): assert look("shop_real")[1] == "You will PAY money. You will not receive anything"


def test_same_name_different_owner():
    a, b = (parse(make_samples.CODES[k]) for k in ("shop_real", "shop_swapped")); assert a["name"] == b["name"] and a["to"] != b["to"]


def test_shop_finds_a_changed_code():
    assert look("shop_real", " Asha.Tea@example ")[0] == "green"; c, h, f = look("shop_swapped", "asha.tea@example"); assert c == "red" and h.startswith("This is NOT your code") and "UPI ID: quick.cash77@example" in f


def test_autopay_and_app_file(): assert look("autopay")[1].startswith("It asks for permission") and look("app_file")[1].startswith("It installs an app file")


def test_other_codes():
    assert explain("https://example.com")[0] == "yellow" and explain("hello")[1] == "This is not a UPI payment code" and explain("")[0] == "grey"


def test_strange_amount_does_not_crash(): assert "PAY money" in explain("upi://pay?pa=a@example&am=abc")[1]


def test_no_picture(tmp_path): f = tmp_path / "x.png"; f.write_text("no"); assert read_qr(f) == ""


BANK = load(S / "statement.csv")


def test_money_came(): assert check(BANK, "6365 1234 0078", 2500) == ("green", "Rs 2,500.00 came on 2027-02-05")


def test_fake_screenshot(): assert check(BANK, "636599990000", 2500)[1].startswith("The money has NOT come")


def test_edited_amount(): assert check(BANK, "636612340155", 5000) == ("red", "Only Rs 50.00 came, not Rs 5,000.00")


def test_own_payment_is_not_income(): assert check(BANK, "636612340102", 64)[0] == "red"


def test_short_number(): assert check(BANK, "12345", 10)[0] == "yellow"


def test_wrong_file(tmp_path):
    f = tmp_path / "a.csv"; f.write_text("a,b\n1,2\n")
    with pytest.raises(ValueError, match="Credit"): load(f)


def test_the_app_checks_a_picture():
    from streamlit.testing.v1 import AppTest
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
    app.file_uploader[0].upload("qr.png", (S / "refund.png").read_bytes(), "image/png").run()
    assert not app.exception and "You will PAY Rs 4,999.00" in app.error[0].value


def test_the_app_opens():
    from streamlit.testing.v1 import AppTest
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run(); assert not app.exception and "UPI Shield" in app.title[0].value and "1930" in app.markdown[-1].value
