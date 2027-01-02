"""Runs the step files like the student does, makes the usual mistakes, and looks at the ready files."""
import csv
import py_compile
from pathlib import Path

import pytest

import ai
import check_me
import practice

HERE = Path(__file__).resolve().parents[1]
STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in (HERE / "steps").glob("step*.py")}
right = lambda r: [bool(ok) for _, ok, _ in r]
first = lambda r: next(h for _, ok, h in r if not ok)


def box(tmp_path, form=None, board=None):
    for name, code in (("my_form.py", form), ("my_board.py", board)):
        if code:
            (tmp_path / name).write_text(code, encoding="utf-8")
    return check_me.results(tmp_path)


def test_every_step_brings_more(tmp_path):
    assert right(box(tmp_path, STEP["1"])) == [True] + [False] * 6
    assert right(box(tmp_path, STEP["2"])) == [True, True] + [False] * 5
    r = box(tmp_path, STEP["3"])
    assert right(r) == [True, True, False, True, False, False, False] and "only then think" in first(r)        # the real mistake of the video
    assert right(box(tmp_path, STEP["4"])) == [True] * 4 + [False] * 3
    assert right(box(tmp_path, STEP["4"], STEP["5"])) == [True] * 5 + [False] * 2
    assert right(box(tmp_path, STEP["4"], STEP["6"])) == [True] * 6 + [False]
    assert all(right(box(tmp_path, STEP["7"], STEP["6"])))


@pytest.mark.parametrize("a, b, words", [
    ("import ai\n", "", "name 'ai' is not defined"), ("import csv\n", "", "name 'csv' is not defined"), ('"a", newline', '"w", newline', "(add)"), ("writerow([name, need])", "writerow([need, name])", "[name, need]"),
    ('if st.button("Send"):', 'if st.button("Send")', "expected ':'"), ('{heat}: {name}', "{name}", "send(f"), ("    heat = ai.sort(need)\n", "    heat = 'hot'\n", "step 3")])
def test_the_hint_names_the_mistake(tmp_path, a, b, words):
    assert a in STEP["4"]
    r = box(tmp_path, STEP["4"].replace(a, b), STEP["6"])
    assert not all(right(r)[:6]) and any(words in h for _, ok, h in r if not ok), r


@pytest.mark.parametrize("a, b, words", [('["hot", "warm", "cold"]', '["cold", "warm", "hot"]', "the loop over people"), (", key=i", "", "key=i"), ('ai.decide(need, "cold")', "pass", "ai.decide")])
def test_the_hints_of_the_board(tmp_path, a, b, words):
    r = box(tmp_path, STEP["4"], STEP["6"].replace(a, b))
    assert not all(right(r)[:6]) and words in first(r), r


def test_a_person_wins_and_the_same_words_are_asked_once(tmp_path, monkeypatch):
    asked = []

    class Answer:
        status_code = 200
        raise_for_status = staticmethod(lambda: None)
        json = staticmethod(lambda: {"message": {"content": '{"heat": "cold"}'}})
    monkeypatch.setattr(ai, "MEMORY", tmp_path / "sorted.json")
    monkeypatch.setattr(ai.requests, "post", lambda *a, **k: asked.append(k["json"]["messages"][1]["content"]) or Answer)
    assert ai.sort("range batao") == ai.sort(" range batao ") == "cold" and asked == ["range batao"]
    ai.decide("range batao", "hot")
    assert ai.sort("range batao") == "hot" and len(asked) == 1


def test_practice_adds_once(tmp_path):
    f = tmp_path / "enquiries.csv"
    assert practice.add(f) == 10 and practice.add(f) == 0
    assert list(csv.reader(f.open(encoding="utf-8", newline="")))[1][0] == "Meera"


def test_files():
    for f in HERE.glob("*.py"):
        py_compile.compile(str(f), doraise=True)
    lines = lambda t: len([x for x in t.splitlines() if x.strip()])
    assert lines(STEP["4"]) + lines(STEP["6"]) == 26
