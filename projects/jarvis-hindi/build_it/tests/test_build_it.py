"""Runs every step file the way a student does, with a pretend microphone, voice and AI model."""
import re
import sys
import types
from pathlib import Path

import numpy as np
import pytest

import face

HERE = Path(__file__).resolve().parents[1]
STEPS = sorted((HERE / "steps").glob("step*.py"))


opened = []


class Stop(Exception):
    pass


def run(name, heard, reply="चाँद सूरज की रोशनी से चमकता है।"):
    said, shown, asked, queue = [], [], [], list(heard)
    opened.clear()

    def listen():
        if not queue:
            raise Stop
        return queue.pop(0)
    mods = {
        "ears": types.SimpleNamespace(listen=listen),
        "mouth": types.SimpleNamespace(say=said.append, VOICE="hm_omega"),
        "face": types.SimpleNamespace(show=lambda who, text: shown.append((who, text))),
        "webbrowser": types.SimpleNamespace(open=opened.append),
        "ollama": types.SimpleNamespace(chat=lambda model, messages, think: asked.append((model, messages[0]["role"], think, messages[1]["content"])) or {"message": {"content": reply}}),
    }
    old = {k: sys.modules.get(k) for k in mods}
    sys.modules.update(mods)
    try:
        exec(compile(next(s for s in STEPS if s.stem.startswith(name)).read_text(encoding="utf-8"), name, "exec"), {})
    except Stop:
        pass
    finally:
        for k, v in old.items():
            sys.modules.pop(k) if v is None else sys.modules.__setitem__(k, v)
    return said, shown, asked, mods


def test_1_speaks():
    assert run("step1", [])[0] == ["नमस्ते, मैं जार्विस हूँ।"]


def test_2_repeats_what_it_heard():
    said, shown, _, _ = run("step2", ["नमस्ते"])
    assert said == ["आपने कहा, नमस्ते"] and shown == [("You", "नमस्ते")]


def test_3_knows_one_word_only():
    assert re.fullmatch(r"अभी \d+ बजकर \d+ मिनट हुए हैं।", run("step3", ["जार्विस अभी समय क्या हुआ है"])[0][0])
    assert run("step3", ["जार्विस टाइम बताओ"])[0] == ["यह मुझे नहीं आता।"]


@pytest.mark.parametrize("heard", ["अभी समय क्या है", "टाइम बताओ"])
def test_4_list_of_words(heard):
    assert "बजकर" in run("step4", [heard])[0][0]
    assert run("step4", ["चाँद क्यों चमकता है"])[0] == ["यह मुझे नहीं आता।"]


def test_5_opens_youtube():
    assert run("step5", ["जार्विस यूट्यूब खोलो"])[0] == ["यूट्यूब खोल रहा हूँ।"] and opened == ["https://www.youtube.com"]
    assert "बजकर" in run("step5", ["टाइम बताओ"])[0][0] and not opened


@pytest.mark.parametrize("step, points", [("step1", 0), ("step2", 1), ("step3", 2), ("step4", 3), ("step5", 4), ("step6", 6), ("step7", 6), ("step8", 7)])
def test_check_me_sees_how_far_the_student_is(step, points, capsys):
    import check_me
    check_me.main(next(s for s in STEPS if s.stem.startswith(step)))
    out = capsys.readouterr().out
    assert f"{points} of 7" in out and ("You can build this alone" in out) == (points == 7)


def test_check_me_finds_an_old_line_and_a_missing_clock(tmp_path, capsys):
    import check_me
    step = lambda n: next(s for s in STEPS if s.stem.startswith(n)).read_text(encoding="utf-8")
    f = tmp_path / "my_jarvis.py"
    f.write_text(step("step6").replace('    face.show("You", text)\n', '    face.show("You", text)\n    mouth.say("आपने कहा, " + text)\n'), encoding="utf-8")
    check_me.main(f)
    out = capsys.readouterr().out
    assert "5 of 7" in out and "Delete the old line" in out
    f.write_text(step("step8").replace("        now = datetime.now()\n        answer = f\"आज", "        answer = f\"आज"), encoding="utf-8")
    check_me.main(f)                                           # works only after somebody has asked for the time
    out = capsys.readouterr().out
    assert "6 of 7" in out and "NameError" in out


def test_check_me_explains_a_broken_file(tmp_path, capsys):
    import check_me
    f = tmp_path / "my_jarvis.py"
    f.write_text("import mouth\nwhile True:\nmouth.say(1)", encoding="utf-8")
    assert check_me.main(f) == 1 and "IndentationError" in capsys.readouterr().out
    assert check_me.main(tmp_path / "nothing.py") == 1


@pytest.mark.parametrize("name", ["step6", "step7", "step8"])
def test_5_thinks_and_keeps_listening(name):
    said, shown, asked, mods = run(name, ["चाँद क्यों चमकता है", "टाइम बताओ"])
    assert said[0] == "चाँद सूरज की रोशनी से चमकता है।" and "बजकर" in said[1]
    assert asked == [("gemma4:e2b", "system", False, "चाँद क्यों चमकता है")] and len(shown) == 4
    assert mods["mouth"].VOICE == ("hf_alpha" if name == "step7" else "hm_omega")


def test_8_date():
    assert re.fullmatch(r"आज \d+ तारीख़ है, महीना \d+।", run("step8", ["आज क्या तारीख है"])[0][0])


def test_steps_are_short():
    """The video promises 24 lines."""
    code = [x for x in next(s for s in STEPS if s.stem.startswith("step6")).read_text(encoding="utf-8").splitlines() if x.strip()]
    assert len(code) == 24


@pytest.fixture
def parts(monkeypatch):
    class Model:
        answers = [[], ["नमस्ते", "जार्विस"]]

        def __init__(self, *a, **k):
            pass

        def transcribe(self, sound, **k):
            return [types.SimpleNamespace(text=f" {t} ") for t in self.answers.pop(0)], None

    class Voice:
        spoken = []

        def __init__(self, *a):
            pass

        def create(self, text, voice, lang):
            self.spoken.append((text, voice, lang))
            return np.zeros(10), 24000

    class Mic:
        def __init__(self, **k):
            self.n = 0

        def __enter__(self):
            return self

        def __exit__(self, *a):
            pass

        def read(self, n):
            self.n += 1
            return np.full((n, 1), .2 if 8 <= self.n < 18 else .001, dtype="float32"), False
    monkeypatch.setitem(sys.modules, "faster_whisper", types.SimpleNamespace(WhisperModel=Model))
    monkeypatch.setitem(sys.modules, "kokoro_onnx", types.SimpleNamespace(Kokoro=Voice))
    monkeypatch.setitem(sys.modules, "sounddevice", types.SimpleNamespace(InputStream=Mic, play=lambda *a: None, wait=lambda: None))
    monkeypatch.setitem(sys.modules, "face", types.SimpleNamespace(state=lambda s: None, show=lambda *a: None, clean=face.clean, alive=lambda: None))
    monkeypatch.setattr(Path, "exists", lambda self: True)
    for m in ("ears", "mouth"):
        monkeypatch.delitem(sys.modules, m, raising=False)
    import ears
    import mouth
    return ears, mouth, Voice


def test_ears_stop_after_silence_and_ignore_noise(parts):
    ears, _, _ = parts
    assert 18 <= len(ears.record()) / ears.BLOCK <= 22
    assert ears.listen() == "नमस्ते जार्विस"               # the first recording had no words


def test_mouth_leaves_out_stars_and_smileys(parts):
    _, mouth, voice = parts
    mouth.VOICE = "hf_alpha"
    mouth.say("**चाँद** चमकता है 😊")
    text, name, lang = voice.spoken[-1]
    assert "*" not in text and "😊" not in text and "चाँद" in text and (name, lang) == ("hf_alpha", "hi")


def test_silent_microphone_gets_a_message(parts, monkeypatch):
    ears, _, _ = parts
    shown = []
    monkeypatch.setattr(ears.face, "show", lambda *a: shown.append(a), raising=False)

    class Quiet:
        n = 0

        def __init__(self, **k):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *a):
            pass

        def read(self, n):
            Quiet.n += 1
            return np.full((n, 1), .2 if 200 <= Quiet.n < 210 else .0001, dtype="float32"), False
    monkeypatch.setattr(ears.sd, "InputStream", Quiet, raising=False)
    ears.record()
    assert len(shown) == 1 and "माइक" in shown[0][1]


def test_mouth_speaks_sentence_by_sentence(parts):
    _, mouth, voice = parts
    voice.spoken.clear()
    mouth.say("चाँद चमकता है। यह सूरज की रोशनी है! ठीक?")
    assert [t for t, *_ in voice.spoken] == ["चाँद चमकता है।", "यह सूरज की रोशनी है!", "ठीक?"]


def test_problem_of_the_voice_is_shown(parts, monkeypatch):
    _, mouth, voice = parts
    monkeypatch.setattr(voice, "create", lambda *a, **k: 1 / 0)
    with pytest.raises(ZeroDivisionError):
        mouth.say("नमस्ते")


def test_only_listed_packages():
    listed = set((HERE / "requirements.txt").read_text().split())
    assert {"faster-whisper", "kokoro-onnx", "sounddevice", "requests", "numpy", "ollama"} == listed
