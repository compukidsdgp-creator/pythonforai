"""The red pen: does every sentence of the report stand in the note that it names? No AI here, only Python.
check(text, notes)     gives (True or False, sentence) for every sentence"""
import re

SMALL = set("the and for are was were with that this from have has had how why what when does did not but they their them there which who can into than then also its it's you your about being been still these those such very some many more most other may might could would".split())


def words(text):
    """The words that matter, cut to 5 letters: octopus and octopuses count as the same."""
    text = text.lower().replace("colour", "color").replace("behaviour", "behavior").replace("gray", "grey")
    return {w[:5] for w in re.findall(r"[a-z]{3,}", text) if w not in SMALL}


def sentences(text):
    """Cuts the report into sentences. The [1] stays with its sentence."""
    text = re.sub(r"([.!?])\s*((?:\[[\d, ]+\]\s*)+)", lambda m: f" {m[2].strip()}{m[1]} ", text)
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if re.search("[A-Za-z]{2}", s)]


def fits(sentence, quote):
    """Half of the words that matter must be in the note, and every number. A "not" or "never" must be there, too."""
    plain = re.sub(r"\[[\d, ]+\]", "", sentence)
    have = words(plain)
    numbers = lambda t: set(re.findall(r"\d+(?:\.\d+)?", re.sub(r"(?<=\d),(?=\d{3})", "", t)))
    no = lambda t: bool(re.search(r"\b(not|never|no|cannot)\b|n['’]t\b", t.lower()))
    return bool(have) and numbers(plain) <= numbers(quote) and no(plain) <= no(quote) and len(have & words(quote)) >= len(have) / 2


def check(text, notes):
    out = []
    for s in sentences(text):
        named = [int(n) for box in re.findall(r"\[([\d, ]+)\]", s) for n in re.findall(r"\d+", box)]
        out.append((any(0 < n <= len(notes) and fits(s, notes[n - 1].text) for n in named), s))
    return out
