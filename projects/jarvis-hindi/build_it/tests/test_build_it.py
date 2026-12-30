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


class Stop(Exception):
    pass


def run(name, heard, reply="चाँद सूरज की रोशनी से चमकता है।"):
    said, shown, asked, queue = [], [], [], list(heard)

    def listen():
        if not queue:
            raise Stop
        return queue.pop(0)
    mods = {
        "ears": types.SimpleNamespace(listen=listen),
        "mouth": types.SimpleNamespace(say=said.append, VOICE="hm_omega"),
        "face": types.SimpleNamespace(show=lambda who, text: shown.append((who, text))),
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


@pytest.mark.parametrize("name", ["step5", "step6", "step7"])
def test_5_thinks_and_keeps_listening(name):
    said, shown, asked, mods = run(name, ["चाँद क्यों चमकता है", "टाइम बताओ"])
    assert said[0] == "चाँद सूरज की रोशनी से चमकता है।" and "बजकर" in said[1]
    assert asked == [("gemma4:e2b", "system", False, "चाँद क्यों चमकता है")] and len(shown) == 4
    assert mods["mouth"].VOICE == ("hf_alpha" if name == "step6" else "hm_omega")


def test_7_date():
    assert re.fullmatch(r"आज \d+ तारीख़ है, महीना \d+।", run("step7", ["आज क्या तारीख है"])[0][0])


def test_steps_are_short():
    """The video promises about 20 lines."""
    code = [x for x in next(s for s in STEPS if s.stem.startswith("step5")).read_text(encoding="utf-8").splitlines() if x.strip()]
    assert 18 <= len(code) <= 21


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


def test_only_listed_packages():
    listed = set((HERE / "requirements.txt").read_text().split())
    assert {"faster-whisper", "kokoro-onnx", "sounddevice", "requests", "numpy", "ollama"} == listed
