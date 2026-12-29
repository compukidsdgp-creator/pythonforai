"""The teacher with the red pen: is every sentence of the report covered by the quote it names? No AI here, only Python."""
import re

SMALL = set("the and for are was were with that this from have has had how why what when does did not but they their them there which who can into than then also its it's you your about being been still these those such very some many more most other may might could would".split())
ENOUGH = 0.5                                                 # half of the words that matter must be in the quote


def words(text):
    """The words that matter, cut to 5 letters: octopus and octopuses count as the same."""
    text = text.lower().replace("colour", "color").replace("behaviour", "behavior").replace("gray", "grey")
    return {w[:5] for w in re.findall(r"[a-z]{3,}", text) if w not in SMALL}


def sentences(report):
    """Cut the report into sentences, and keep the [1] with its sentence."""
    report = re.sub(r"([.!?])\s*((?:\[[\d, ]+\]\s*)+)", lambda m: f" {m[2].strip()}{m[1]} ", report)
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", report) if words(s)]


def check(report, quotes):
    """quotes: the notes, in the order [1], [2], ... Returns [(ok, sentence, reason)]."""
    out = []
    for s in sentences(report):
        numbers = [int(n) for box in re.findall(r"\[([\d, ]+)\]", s) for n in re.findall(r"\d+", box)]
        plain = re.sub(r"\[[\d, ]+\]", "", s)
        if not numbers: out.append((False, s, "no source")); continue
        if any(not 1 <= n <= len(quotes) for n in numbers): out.append((False, s, "this source does not exist")); continue
        text = " ".join(quotes[n - 1] for n in numbers)
        lost = [n for n in re.findall(r"\d[\d,.]*\d|\d", plain) if n not in text]
        if lost: out.append((False, s, f"the number {lost[0]} is not in the quote")); continue
        have = words(plain); share = len(have & words(text)) / len(have)
        out.append((share >= ENOUGH, s, f"{share:.0%} of the words are in the quote"))
    return out
