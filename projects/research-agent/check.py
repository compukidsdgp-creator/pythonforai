"""The teacher with the red pen: is every sentence of the report really in the page it names? No AI here, only Python."""
import re

SMALL = set("the and for are was were with that this from have has had how why what when does did not but they their them there which who can into than then also its it's you your about being been still".split())
ENOUGH = 0.6                                                 # so many of the words must stand close together in the source


def words(text):
    """The words that matter, cut to 5 letters: octopus and octopuses count as the same."""
    return {w[:5] for w in re.findall(r"[a-z]{3,}", text.lower()) if w not in SMALL}


def passage(claim, text):
    """The 3 neighbouring sentences of the page that fit the claim best: (how well, the passage).
    Comparing with the whole page would be too easy: a long page has nearly every word somewhere."""
    have, lines = words(claim), [s for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]
    if not have or not lines: return 0, ""
    near = [" ".join(lines[i:i + 3]) for i in range(max(1, len(lines) - 2))]
    best = max(near, key=lambda n: len(have & words(n)))
    return len(have & words(best)) / len(have), best


def sentences(report):
    """Cut the report into sentences, and keep the [1] with its sentence."""
    report = re.sub(r"([.!?])\s*((?:\[\d+\]\s*)+)", lambda m: f" {m[2].strip()}{m[1]} ", report)
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", report) if words(s)]


def check(report, sources):
    """sources: the text of each page, in the order [1], [2], ... Returns [(ok, sentence, reason)]."""
    out = []
    for s in sentences(report):
        numbers = [int(n) for n in re.findall(r"\[(\d+)\]", s)]
        plain = re.sub(r"\[\d+\]", "", s)
        if not numbers: out.append((False, s, "no source")); continue
        if any(not 1 <= n <= len(sources) for n in numbers): out.append((False, s, "this source does not exist")); continue
        text = " ".join(sources[n - 1] for n in numbers)
        lost = [n for n in re.findall(r"\d[\d,.]*\d|\d", plain) if n not in text]
        if lost: out.append((False, s, f"the number {lost[0]} is not in the source")); continue
        share, where = max(passage(plain, sources[n - 1]) for n in numbers)
        out.append((share >= ENOUGH, s, f"{share:.0%} fits: {where[:160]}"))
    return out
