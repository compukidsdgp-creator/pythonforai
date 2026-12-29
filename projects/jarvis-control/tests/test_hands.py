import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1]))
import hands
import sample_files
from sounds import alike, score, skeleton


@pytest.fixture(autouse=True)
def home(tmp_path, monkeypatch):
    """A practice home with sample files. Nothing is really opened or played: the calls are written down."""
    sample_files.make(tmp_path)
    did = []
    monkeypatch.setattr(hands, "HOME", tmp_path)
    monkeypatch.setattr(hands, "show", lambda p: did.append(("show", Path(p).name)))
    monkeypatch.setattr(hands, "start", lambda a: did.append(("start", a)))
    monkeypatch.setattr(hands.Player, "play", lambda self, p: (did.append(("play", Path(p).name)), setattr(self, "on", True)))
    monkeypatch.setattr(hands.Player, "stop", lambda self: did.append(("stop", None)) or True)
    return did


@pytest.mark.parametrize("hindi, english", [("रिज़्यूमे", "resume"), ("रेज्यूमे", "Resume"), ("इलेक्ट्रिसिटी", "electricity"), ("फोटो", "photo"), ("साइंस", "science"), ("वैकेशन", "vacation"), ("फिजिक्स", "physics"), ("मार्कशीट", "marksheet"), ("इनवॉइस", "invoice")])
def test_same_sound(hindi, english):
    assert skeleton(hindi) == skeleton(english) and alike(hindi, english) == 1


def test_different_sound_and_numbers():
    assert alike("रिज़्यूमे", "bill") < .5 and alike("2", "2") == 1 and alike("२", "2") == 1 and alike("2", "3") == 0
    assert score(["टाइम", "टेबल"], "timetable") == 1 and score([], "x") == 0 and score(["बिल"], "...") == 0


@pytest.mark.parametrize("said, what", [
    ("कैलकुलेटर खोलो", ("start", "कैलकुलेटर")), ("नोटपैड खोल दो", ("start", "नोटपैड")), ("ज़रा ब्राउज़र खोलिए", ("start", "ब्राउज़र")),
    ("मेरा रिज़्यूमे खोलो", ("show", "resume.pdf")), ("बिजली का बिल खोलो", ("show", "electricity-bill-january.pdf")),
    ("सेल्स रिपोर्ट वाली फ़ाइल खोलो", ("show", "Sales_Report_2026.csv")), ("टाइम टेबल दिखाओ", ("show", "timetable.png")),
    ("एडमिट कार्ड खोलो", ("show", "admit-card.pdf")), ("डाउनलोड फ़ोल्डर खोलो", ("show", "Downloads")), ("डाएनलोर फोल्डर खोलो।", ("show", "Downloads")),
    ("बारिश वाला गाना चलाओ", ("play", "barish.wav")), ("नोट पैड खोलो", ("start", "नोटपैड")), ("डाउनलोड खोलो", ("show", "Downloads")), ("गाने का फोल्डर खोलो", ("show", "Music")),
    ("मुझे बारिश वाला गाना सुनाओ", ("play", "barish.wav")), ("बारिश गाना प्ले करो", ("play", "barish.wav")), ("म्यूज़िक बंद करो", ("stop", None)), ("जल्दी से मेरा रिज़्यूमे दिखाओ", ("show", "resume.pdf")), ("सुबह वाली धुन बजाओ", ("play", "subah.wav")), ("गाना बंद करो", ("stop", None)),
])
def test_right_thing_is_opened(home, said, what):
    assert hands.do(said) and home == [what]


def test_any_song(home):
    assert hands.do("कोई गाना चलाओ") and home[0][0] == "play"


@pytest.mark.parametrize("said", ["पुरानी फ़ाइलें डिलीट करो", "पुरानी फाइले दिलीट करो", "मेरा रिज़्यूमे मिटा दो", "लैपटॉप शटडाउन करो", "यह फ़ाइल हटाओ", "सबको मेल भेजो", "पेमेंट कर दो", "लैपटॉप बंद करो", "क्या तुम सब फ़ाइलें डिलीट कर दोगे", "रिज़्यूमे खोलो और डिलीट कर दो"])
def test_it_never_deletes_sends_or_switches_off(home, said):
    assert hands.do(said) == hands.refuse("") and home == []


@pytest.mark.parametrize("said", ["आसमान नीला क्यों दिखता है", "ताला कैसे खोलते हैं", "दरवाज़ा खोलो", "नोट करो कि पेमेंट करनी है", "मेरे नोट सुनाओ", "फ़ाइल डिलीट कैसे करते हैं", "यूट्यूब खोलो", "अभी समय क्या हुआ है", "", "समय दिखाओ", "राज़ खोलो", "बोतल खोलो", "टेबल दिखाओ", "कार दिखाओ", "रसीद खोलो", "मेरी पेमेंट आ गई", "जन्मदिन पर किसने भेजा", "आधार कार्ड खोलो", "फरवरी का बिजली का बिल खोलो", "सेल्स रिपोर्ट 2025 खोलो", "चाय बना दो", "मुझे दवा दो", "पढ़ाई पर ध्यान दो", "खाना लगाओ"])
def test_other_sentences_go_to_the_rest_of_jarvis(home, said):
    assert hands.do(said) is None and home == []


@pytest.mark.parametrize("said", ["कैलकुलेटर मत खोलो", "गाना मत चलाओ", "वो फ़ाइल नहीं खोलो"])
def test_no_means_no(home, said):
    assert hands.do(said) == hands.leave("") and home == []


def test_a_problem_is_said_and_does_not_stop_jarvis(home, monkeypatch):
    def broken(*a): raise RuntimeError("no speaker")
    monkeypatch.setattr(hands.Player, "play", broken)
    monkeypatch.setattr(hands, "show", broken)
    assert "नहीं खुला" in hands.do("गाना चलाओ") and "नहीं खुला" in hands.do("रिज़्यूमे खोलो")


def test_a_folder_or_a_way_out_is_not_a_file(home, tmp_path):
    (tmp_path / "Documents/diary.pdf").mkdir()
    (tmp_path / "secret.pdf").write_text("x")
    try:
        (tmp_path / "Documents/passport.pdf").symlink_to(tmp_path / "secret.pdf")
        (tmp_path / "Documents/broken.pdf").symlink_to(tmp_path / "nothing.pdf")
    except OSError:
        pass                                                      # Windows may not allow links
    for name in ("डायरी", "पासपोर्ट", "ब्रोकन"):
        assert "नहीं मिली" in hands.do(f"{name} फ़ाइल खोलो")
    assert home == []


def test_the_name_is_found_behind_the_words_of_a_song(monkeypatch):
    import types
    jarvis = types.ModuleType("jarvis")
    jarvis.answer, jarvis.main = (lambda q: "old"), None
    jarvis.called = lambda text: next((" ".join(text.split()[i + 1:]) for i in range(min(3, len(text.split()))) if text.split()[i] == "जार्विस"), None)
    ears = types.ModuleType("ears")
    ears.WORDS = ""
    monkeypatch.setitem(sys.modules, "jarvis", jarvis)
    monkeypatch.setitem(sys.modules, "ears", ears)
    monkeypatch.delitem(sys.modules, "jarvis_with_hands", raising=False)
    import jarvis_with_hands  # noqa: F401
    long = "ला ला ला ला ला जार्विस गाना बंद करो"
    monkeypatch.setattr(hands.player, "on", False)
    assert jarvis.called(long) is None and jarvis.called("जार्विस समय बताओ") == "समय बताओ"
    hands.player.on = True
    assert jarvis.called(long) == "गाना बंद करो"
    assert jarvis.answer("कैलकुलेटर खोलो") == "कैलकुलेटर खोल रहा हूँ।" and jarvis.answer("चाँद क्यों चमकता है") == "old"


def test_a_missing_file_or_song_is_said_clearly(home):
    assert "नहीं मिली" in hands.do("पासपोर्ट वाली फ़ाइल खोलो") and "नहीं मिला" in hands.do("पहाड़ वाला गाना चलाओ") and home == []
    assert hands.do("फ़ाइल खोलो") == "कौन-सी फ़ाइल खोलूँ?"


def test_a_program_is_never_opened_as_a_file(home, tmp_path):
    for bad in ("virus.exe", "virus.bat", "virus.py", "virus.lnk", ".virus.pdf"):
        (tmp_path / "Downloads" / bad).write_text("x")
    assert "नहीं मिली" in hands.do("वायरस फ़ाइल खोलो") and home == []


def test_files_outside_the_three_folders_are_not_found(home, tmp_path):
    (tmp_path / "Secret").mkdir()
    (tmp_path / "Secret" / "diary.txt").write_text("x")
    assert "नहीं मिली" in hands.do("डायरी फ़ाइल खोलो") and home == []


def test_of_two_equal_names_the_newest_is_opened(home, tmp_path):
    import os
    new, old = tmp_path / "Downloads/resume.docx", tmp_path / "Documents/resume.pdf"
    new.write_text("x")
    os.utime(old, (1, 1))
    hands.do("रिज़्यूमे खोलो")
    assert home == [("show", "resume.docx")]


def test_an_app_that_is_not_installed(home, monkeypatch):
    def gone(app): raise FileNotFoundError
    monkeypatch.setattr(hands, "start", gone)
    assert "नहीं मिला" in hands.do("पेंट खोलो")


def test_spoken_words_are_never_part_of_a_command():
    text = Path(hands.__file__).read_text(encoding="utf-8")
    assert "shell=True" not in text and "os.system" not in text
    assert all(isinstance(c, list) and len(cs) == 3 for cs in hands.APPS.values() for c in cs)


def test_sample_files_never_replace_yours(tmp_path):
    f = tmp_path / "Documents/resume.pdf"
    f.write_text("mine")
    assert sample_files.make(tmp_path) == [] and f.read_text() == "mine"


HEARD = Path(__file__).parent / "heard.json"


@pytest.mark.skipif(not HEARD.exists(), reason="no recording yet")
def test_what_whisper_really_wrote(home):
    for x in json.loads(HEARD.read_text(encoding="utf-8")):
        home.clear()
        hands.do(x["heard"].replace(",", " ").split(None, 1)[1])      # without the name
        assert (home[0][1] or "stop" if home else "refused") == x["did"], x
