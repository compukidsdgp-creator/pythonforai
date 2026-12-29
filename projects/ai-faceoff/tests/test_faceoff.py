import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import apps  # noqa: E402
import faceoff as f  # noqa: E402
from how_often import shortcut  # noqa: E402

TRIP = dict(Asha=-40000, Kabir=25000, Meera=20000, Ravi=-45000, Tara=-10000, Joy=50000)


def test_reading_money():
    assert apps.paise("₹1,064.50") == 106450 and apps.paise("gets ₹0.05") == 5 and apps.paise("₹12") == 1200


def test_the_trip_adds_up():
    b = dict.fromkeys(f.SIX, 0)
    for _, amount, payer, who in f.TRIP:
        b[payer] += amount * 100
        for n in who.split():
            b[n] -= amount * 100 // len(who.split())
    assert b == TRIP


def test_four_are_enough_and_the_shortcut_needs_five():
    four = [("Asha", "Joy", 40000), ("Tara", "Joy", 10000), ("Ravi", "Kabir", 25000), ("Ravi", "Meera", 20000)]
    assert f.fewest(TRIP) == 4 and f.settled(TRIP, four) and shortcut(TRIP) == 5
    assert not f.settled(TRIP, four[:3]) and f.fewest({"a": 5, "b": -5, "c": 0}) == 1


def test_spacing_rule():
    small = dict(x=100, y=100, w=10, h=16)
    assert f.far(small, [dict(x=140, y=90, w=80, h=30)]) and not f.far(small, [dict(x=112, y=100, w=10, h=16)])


def test_three_real_answers():
    now, saved = f.run(), json.loads((ROOT / "tests/real_run.json").read_text(encoding="utf-8"))["results"]
    assert {n: [x["ok"] for x in r] for n, r in now.items()} == {n: [x["ok"] for x in r] for n, r in saved.items()}
    assert {n: sum(x["ok"] for x in r) for n, r in now.items()} == {"ChatGPT": 11, "Gemini": 11, "Claude": 12}


def test_weak_spots_outside_the_list():
    import weak_spots
    assert all(weak for _, weak in weak_spots.run().values())
