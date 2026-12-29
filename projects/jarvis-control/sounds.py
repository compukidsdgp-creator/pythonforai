"""Jarvis hears Hindi letters, but your files have English names. So we compare how words sound.

    skeleton("रिज़्यूमे") == skeleton("resume") == "rsm"      (only the consonants, and close sounds count as one)"""
import re
from difflib import SequenceMatcher

HINDI = {}
for letters, sound in (("कखक़ख़", "k"), ("गघग़", "g"), ("चछ", "c"), ("जझसशषज़", "s"), ("टठतथ", "t"), ("डढदधड़ढ़", "d"), ("नणङञंँ", "n"),
                       ("प", "p"), ("फफ़", "f"), ("बभ", "b"), ("म", "m"), ("रऋृ", "r"), ("ल", "l"), ("व", "v")):
    for letter in letters:
        HINDI[letter] = sound
PAIRS = (("tion", "sn"), ("ph", "f"), ("sh", "s"), ("ch", "C"), ("th", "t"), ("kh", "k"), ("gh", "g"), ("bh", "b"), ("dh", "d"), ("jh", "s"), ("ck", "k"), ("x", "ks"))
ENGLISH = {**dict.fromkeys("kq", "k"), "g": "g", "C": "c", **dict.fromkeys("jsz", "s"), "t": "t", "d": "d", "n": "n", "p": "p", "f": "f", "b": "b", "m": "m", "r": "r", "l": "l", **dict.fromkeys("vw", "v")}


def skeleton(word):
    """The sound of a word in a few letters. Numbers stay as they are."""
    word = word.lower()
    if re.search("[a-z]", word):
        for a, b in PAIRS:
            word = word.replace(a, b)
        word = re.sub("c(?=[eiy])", "s", word).replace("c", "k")
        out = [ENGLISH.get(ch, ch if ch.isdigit() else "") for ch in word]
    else:
        word = word.replace("क्ष", "कश").replace("ज्ञ", "गय")
        out = [HINDI.get(ch, str(int(ch)) if ch.isdigit() else "") for ch in word if ch != "़"]
    return re.sub(r"([a-z])\1+", r"\1", "".join(out))


def alike(a, b):
    """0 = different, 1 = the same sound."""
    x, y = skeleton(a), skeleton(b)
    if not x or not y:
        return 0.0
    if x.isdigit() or y.isdigit():
        return float(x == y)
    return SequenceMatcher(None, x, y, autojunk=False).ratio()


def words_of(name):
    """'Resume_Final2.pdf' → ['Resume', 'Final', '2']"""
    return re.findall(r"[A-Z]?[a-z]+|[A-Z]+(?![a-z])|\d+|[\u0900-\u0965\u0970-\u097F]+", name)


def score(spoken, name):
    """How well do the spoken words fit this name? Every spoken word looks for its best partner, and no word may be left alone.
    'टाइम टेबल' and 'timetable' are cut differently, so all the words together get a try too."""
    have = words_of(name)
    if not spoken or not have:
        return 0.0
    if {skeleton(w) for w in spoken if w.isdigit()} - {skeleton(h) for h in have if h.isdigit()}:
        return 0.0                                                 # a year or a number must be exactly right
    each = [max(alike(w, h) for h in have) for w in spoken]
    each = sum(each) / len(each) if min(each) >= 0.6 else 0.0      # 'फरवरी का बिल' must not open the bill of January
    whole = alike(" ".join(spoken), " ".join(have)) if len(spoken) > 1 else 0.0
    return max(each, whole)
