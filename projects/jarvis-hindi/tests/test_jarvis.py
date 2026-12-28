import json
from datetime import datetime
from pathlib import Path

import numpy as np
import pytest
import requests

import brain
import ears
import jarvis
import mouth
import skills


@pytest.mark.parametrize("heard, question", [
    ("जार्विस, अभी समय क्या हुआ है?", "अभी समय क्या हुआ है?"),
    ("जारविस समय बताओ।", "समय बताओ"),
    ("सुनो जार्विस मौसम कैसा है", "मौसम कैसा है"),
    ("जार्विस", ""),
    ("मम्मी खाना कब बनेगा", None),
    ("यह सर्विस अच्छी है", None),
])
def test_only_answers_to_its_name(heard, question):
    assert jarvis.called(heard) == question


def test_time_is_exact():
    assert skills.tell_time("", datetime(2027, 2, 2, 7, 13)) == "अभी सुबह के 7 बजकर 13 मिनट हुए हैं।"
    assert skills.tell_time("", datetime(2027, 2, 2, 17, 0)) == "अभी शाम के 5 बजे हैं।"
    assert "दोपहर के 12" in skills.tell_time("", datetime(2027, 2, 2, 12, 5)) and "रात के 12" in skills.tell_time("", datetime(2027, 2, 2, 0, 5))


def test_date():
    assert skills.tell_date("", datetime(2027, 2, 2)) == "आज मंगलवार है, 2 फ़रवरी।"


def test_right_skill_gets_the_job():
    assert skills.find("अभी समय क्या हुआ है") is skills.tell_time
    for q in ("कितने बजे हैं", "अभी समय क्या है", "समय क्या है", "अभी टाइम क्या हो रहा है", "टाइम बताओ"):
        assert skills.find(q) is skills.tell_time, q
    assert skills.find("आज तारीख़ क्या है") is skills.tell_date
    assert skills.find("नोट करो कि कल फ़ीस जमा करनी है") is skills.save_note
    assert skills.find("मेरे नोट सुनाओ") is skills.read_notes
    assert skills.find("आसमान नीला क्यों दिखता है") is None
    assert skills.find("परीक्षा के समय घबराहट क्यों होती है") is None


def test_notes(tmp_path, monkeypatch):
    monkeypatch.setattr(skills, "NOTES", tmp_path / "notes.txt")
    assert skills.read_notes("") == "अभी कोई नोट नहीं है।"
    assert skills.save_note("नोट करो कि कल फ़ीस जमा करनी है।") == "लिख लिया।"
    assert skills.read_notes("") == "आपके नोट: कल फ़ीस जमा करनी है।"
    skills.save_note("नोट कर लो कि दूध लाना है")
    assert skills.read_notes("").endswith("दूध लाना है।")
    skills.save_note("नोट करो की मम्मी की दवाई लानी है")
    assert "मम्मी की दवाई लानी है" in skills.read_notes("")


def test_unknown_site_goes_to_the_brain(monkeypatch):
    monkeypatch.setattr(brain, "think", lambda q: "brain")
    assert jarvis.answer("ताला कैसे खोलते हैं") == "brain"


def test_no_internet_and_no_brain_give_a_clear_sentence(monkeypatch):
    def down(*a, **k): raise requests.ConnectionError
    monkeypatch.setattr(requests, "get", down); monkeypatch.setattr(requests, "post", down)
    assert "इंटरनेट" in skills.weather("") and "ओलामा" in brain.think("नमस्ते")


def test_answer_has_only_words_to_speak():
    assert brain.clean("**नमस्ते!** 😊\n* पहला `काम`") == "नमस्ते! पहला काम"


def test_brain_remembers_the_last_talk(monkeypatch):
    sent = []
    class R:
        status_code = 200
        def raise_for_status(self): pass
        def json(self): return {"message": {"content": "ठीक है।"}}
    monkeypatch.setattr(requests, "post", lambda url, json, timeout: sent.append(json["messages"]) or R())
    brain.memory.clear(); brain.think("पहला"); brain.think("दूसरा")
    assert [m["content"] for m in sent[1]][1:] == ["पहला", "ठीक है।", "दूसरा"]
    brain.memory.clear()


def test_empty_answer_is_never_spoken(monkeypatch):
    class R:
        status_code = 200
        def raise_for_status(self): pass
        def json(self): return {"message": {"content": "😊"}}
    monkeypatch.setattr(requests, "post", lambda *a, **k: R())
    assert "फिर पूछिए" in brain.think("नमस्ते") and not brain.memory
    R.status_code = 404
    assert "मॉडल नहीं मिला" in brain.think("नमस्ते")


def test_a_problem_does_not_stop_jarvis(monkeypatch):
    seen, tries = [], []
    class Stop(BaseException): pass
    def broken(face):
        tries.append(1)
        if len(tries) == 3: raise Stop
        raise OSError("no microphone")
    monkeypatch.setattr(jarvis, "_listen", broken); monkeypatch.setattr(jarvis.time, "sleep", lambda s: None)
    face = type("F", (), {"show": lambda self, state, text=None: seen.append(text)})()
    with pytest.raises(Stop):
        jarvis.listen_forever(face)
    assert len(tries) == 3 and "OSError" in seen[0]


def test_recording_stops_after_a_quiet_second():
    quiet, loud = np.full(ears.BLOCK, .001, np.float32), np.full(ears.BLOCK, .2, np.float32)
    blocks = iter([quiet] * 5 + [loud] * 12 + [quiet] * 4 + [loud] * 3 + [quiet] * 30)
    assert len(ears.cut(blocks, .001)) == (12 + 4 + 3 + 10) * ears.BLOCK
    assert len(ears.cut(iter([quiet] * 20), .001)) == 0


def test_voice_files_have_a_fixed_home():
    assert mouth.BASE.startswith("https://github.com/thewh1teagle/kokoro-onnx/releases/")


def who(heard):
    """Which part of Jarvis answers this sentence?"""
    q = jarvis.called(heard)
    job = skills.find(q) if q else None
    return "nobody" if q is None else job.__name__ if job else "brain"


HEARD = json.loads((Path(__file__).parent / "heard.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("said, heard, job", HEARD["with word list"])
def test_real_sentences_reach_the_right_job(said, heard, job):
    """What Whisper really wrote for 12 Hindi sentences in two voices (28 Dec 2026)."""
    assert who(said) == job and who(heard) == job
