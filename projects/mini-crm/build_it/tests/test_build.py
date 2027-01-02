"""Runs the step files like the student does, makes the usual mistakes, and looks at the ready files."""
import py_compile
import runpy
import sqlite3
import sys
import types
from datetime import date
from pathlib import Path

import pytest

import check_me
import practice

HERE = Path(__file__).resolve().parents[1]
STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in (HERE / "steps").glob("step*.py")}
right = lambda r: [bool(ok) for _, ok, _ in r]
first = lambda r: next(h for _, ok, h in r if not ok)


def box(tmp_path, code):
    (tmp_path / "my_diary.py").write_text(code, encoding="utf-8")
    return check_me.results(tmp_path)


def test_every_step_brings_more(tmp_path):
    want = {"1": [1, 0, 0, 0, 0, 0, 0], "2": [1, 0, 0, 0, 0, 0, 0], "3": [1, 1, 1, 0, 0, 0, 0], "4": [1, 1, 1, 1, 1, 0, 0], "5": [1, 1, 1, 1, 1, 1, 0], "6": [1] * 7}
    for n, w in want.items():
        assert right(box(tmp_path, STEP[n])) == [bool(x) for x in w], (n, box(tmp_path, STEP[n]))


@pytest.mark.parametrize("a, b, words", [
    ("import sqlite3\n", "", "name 'sqlite3' is not defined"), ("        db.commit()\n    else", "    else", "commit"), ("if step and day:", "if step:", "if step and day"), ("day IS NULL OR ", "", "IS NULL"),
    (", key=rowid", "", "key=rowid"), ("day <= date", "day >= date", "date('now'"), ("+2 days') \"\n                   \"WHERE rowid = ?\", (rowid,))", "+2 days')\")", "WHERE rowid"), ('if st.button("Save"):', 'if st.button("Save")', "SyntaxError"), ("VALUES (?, ?, ?, ?)", "VALUES (?, ?, ?)", "columns")])
def test_the_hint_names_the_mistake(tmp_path, a, b, words):
    assert a in STEP["5"]
    r = box(tmp_path, STEP["5"].replace(a, b, 1))
    assert not all(right(r)[:6]) and any(words in h for _, ok, h in r if not ok), r


def test_practice_and_morning(tmp_path, monkeypatch):
    f = tmp_path / "diary.db"
    assert practice.add(f, date.today()) == 8 and practice.add(f, date.today()) == 0
    db = sqlite3.connect(f)
    db.execute("INSERT INTO orders VALUES ('Neha', 'sherwani', NULL, NULL)")
    db.commit()
    sent = []
    monkeypatch.setitem(sys.modules, "send", types.SimpleNamespace(send=sent.append))
    monkeypatch.chdir(tmp_path)
    runpy.run_path(str(HERE / "morning.py"))
    assert sent == ["4 today: Ravi (send photos), Meera (tell the price), Kabir (say that it is here), Neha (no step!)"]


def test_an_old_diary_is_explained(tmp_path):
    db = sqlite3.connect(tmp_path / "diary.db")
    db.execute("CREATE TABLE orders (name, what)")
    db.commit()
    with pytest.raises(SystemExit, match="Delete diary.db"):
        practice.add(tmp_path / "diary.db")


def test_files():
    for f in HERE.glob("*.py"):
        py_compile.compile(str(f), doraise=True)
    assert len([x for x in STEP["5"].splitlines() if x.strip()]) <= 25
