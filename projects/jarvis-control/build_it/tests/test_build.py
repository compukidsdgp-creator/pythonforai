"""Runs every step file like the student does, makes the usual mistakes, and looks at the ready files."""
import os
import py_compile
import shutil
import types
import sys
from pathlib import Path

import pytest

import check_me
import my_files
import practice_files
import sounds

HERE = Path(__file__).resolve().parents[1]
STEPS = {p.stem[4]: p for p in (HERE / "steps").glob("step*.py")}


def box(tmp_path, n, change=(), jarvis=True):
    code = STEPS[n].read_text(encoding="utf-8")
    for a, b in change:
        assert a in code, a
        code = code.replace(a, b)
    (tmp_path / "my_hands.py").write_text(code, encoding="utf-8")
    shutil.copy(HERE / ("steps/my_jarvis_with_hands.py" if jarvis else "my_jarvis.py"), tmp_path / "my_jarvis.py")
    return check_me.results(tmp_path)


right = lambda r: [ok for _, ok, _ in r]
first = lambda r: next(h for _, ok, h in r if not ok)


@pytest.fixture(autouse=True)
def put_back():
    old, had = list(my_files.FOLDERS), getattr(os, "startfile", None)
    yield
    my_files.FOLDERS[:] = old
    if had is None and hasattr(os, "startfile"):
        del os.startfile


def test_step_1_and_2_open_one_app(monkeypatch, capsys):
    opened = []
    monkeypatch.setattr(os, "startfile", opened.append, raising=False)
    exec(STEPS["1"].read_text(encoding="utf-8"), {})
    exec(STEPS["2"].read_text(encoding="utf-8"), {})
    assert opened == ["notepad.exe", "mspaint.exe"] and capsys.readouterr().out.strip() == "पेंट खोल रहा हूँ।"


def test_every_step_brings_more(tmp_path):
    assert right(box(tmp_path, "3")) == [True, True, False, False, False, True, False]
    assert right(box(tmp_path, "4")) == [True, True, True, True, False, True, False]
    assert right(box(tmp_path, "5")) == [True, True, True, True, False, True, False]
    assert right(box(tmp_path, "6")) == [True] * 6 + [False]
    assert all(right(box(tmp_path, "7")))


def test_the_two_real_mistakes_of_the_video(tmp_path, monkeypatch):
    """मत is not heard in step 3, and the English file name is not found in step 5."""
    opened = []
    monkeypatch.setattr(os, "startfile", opened.append, raising=False)
    g = {}
    exec(STEPS["3"].read_text(encoding="utf-8"), g)
    g["do"]("जार्विस नोटपैड मत खोलो")
    assert opened == ["notepad.exe"]
    opened.clear()
    practice_files.make(tmp_path)
    my_files.FOLDERS[:] = [tmp_path]
    g = {}
    exec(STEPS["5"].read_text(encoding="utf-8"), g)
    assert g["do"]("जार्विस मेरा रिज़्यूमे खोलो") is None and not opened
    exec(STEPS["6"].read_text(encoding="utf-8"), g)
    assert g["do"]("जार्विस मेरा रिज़्यूमे खोलो") and [p.name for p in opened] == ["Resume.pdf"]


@pytest.mark.parametrize("a, b, words", [
    ("import sounds\n", "", "NameError: name 'sounds' is not defined"), ("import my_files\n", "", "NameError: name 'my_files'"), ("def do(text):", "def do(text)", "SyntaxError"),
    ("os.startfile(APPS[name])", "os.startfile(name)", "os.startfile(APPS[name])"), ("os.startfile(APPS[name])", "os.startfil(APPS[name])", "AttributeError"), ('"पेंट": "mspaint.exe"}', '"पेंट": "mspaint.exe"', "SyntaxError"),
    ('NO = ["मत", "नहीं"]', 'NO = ["मत"]', "The list NO"), ("return None", "pass", "The list OPEN"), ("sounds.same(text, file.stem)", "file.stem in text", "sounds.same(text, file.stem)"),
    ('            return "मिल गया, खोल रहा हूँ।"\n', "", "more than one"), ("def do(text):", "def du(text):", "There is no def do"), ("    if any(word", "   if any(word", "IndentationError")])
def test_the_hint_names_the_mistake(tmp_path, a, b, words):
    r = box(tmp_path, "6", [(a, b)])
    assert not all(right(r)[:6]) and words in first(r), first(r)


def test_forgotten_things(tmp_path):
    assert "not in this folder" in first(check_me.results(tmp_path))
    assert "before anybody asks" in first(box(tmp_path, "2"))
    assert "import my_hands" in first(box(tmp_path, "6", jarvis=False))


def test_sounds_find_the_right_thing_and_no_other():
    for said, name in (("रिज्यूमे", "Resume"), ("रिज्यूम", "Resume"), ("बारिश वाला गाना", "Barish"), ("बिजली का बिल", "Bijli_Bill_January"), ("नोट पैड", "नोटपैड"), ("कलकौलेटर", "कैलकुलेटर"), ("टाइम टेबल", "timetable")):
        assert sounds.same(f"जार्विस मेरा {said} खोलो", name), said
    for said, name in (("मार्कशीट", "Resume"), ("फरवरी का बिल", "Bijli_Bill_January"), ("", "Resume"), ("बारिश", "Resume"), ("रिज्यूमे 2025", "Resume 2026")):
        assert not sounds.same(f"जार्विस {said} खोलो", name), said


def test_only_harmless_files_newest_first(tmp_path):
    for i, n in enumerate(("old.pdf", "virus.exe", "run.bat", "page.html", "new.pdf", "~$open.docx", ".hidden.pdf")):
        (tmp_path / n).write_text("x")
        os.utime(tmp_path / n, (1_700_000_000 + i,) * 2)
    my_files.FOLDERS[:] = [tmp_path, tmp_path / "is not there"]
    assert [f.name for f in my_files.all_files()] == ["new.pdf", "old.pdf"]


def test_jarvis_with_hands_runs(monkeypatch):
    """Both Jarvis files: the clock first, then the hands, then the AI or the honest sentence."""
    for name in ("my_jarvis_with_hands.py", "my_ai_jarvis_with_hands.py"):
        said, ask = [], ["जार्विस अभी समय क्या हुआ है", "जार्विस नोटपैड खोलो", "जार्विस चाँद क्यों चमकता है"]

        def listen():
            if not ask:
                raise EOFError
            return ask.pop(0)
        for k, v in dict(ears=dict(listen=listen), face=dict(show=lambda *a: None), mouth=dict(say=said.append), my_hands=dict(do=lambda t: "नोटपैड खोल रहा हूँ।" if "नोटपैड" in t else None), ollama=dict(chat=lambda *a, **k: {"message": {"content": "सूरज की रोशनी से।"}})).items():
            monkeypatch.setitem(sys.modules, k, types.SimpleNamespace(**v))
        with pytest.raises(EOFError):
            exec((HERE / "steps" / name).read_text(encoding="utf-8"), {})
        assert "बजकर" in said[0] and said[1] == "नोटपैड खोल रहा हूँ।" and said[2] in ("यह मुझे अभी नहीं आता।", "सूरज की रोशनी से।")


def test_files_are_complete():
    for f in HERE.glob("*.py"):
        py_compile.compile(str(f), doraise=True)
    words = (HERE / "words.txt").read_text(encoding="utf-8").splitlines()
    import re
    for t in re.findall(r'"([^"]*[\u0900-\u097F][^"]*)"', STEPS["6"].read_text(encoding="utf-8")):
        assert t in words, t
    lines = lambda f: [x for x in Path(f).read_text(encoding="utf-8").splitlines() if x.strip()]
    assert len(lines(STEPS["6"])) + 2 <= 25
    assert len(set(lines(HERE / "steps/my_jarvis_with_hands.py")) - set(lines(HERE / "my_jarvis.py"))) == 2


def test_practice_files_open(tmp_path):
    assert sorted(practice_files.make(tmp_path)) == sorted(f.name for f in tmp_path.iterdir())
    assert (tmp_path / "Resume.pdf").read_bytes().startswith(b"%PDF")
