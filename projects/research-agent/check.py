"""The teacher with the red pen: is every sentence of the report really in the page it names? No AI here, only Python."""
import re

from tools import words

ENOUGH = 0.6                                                 # so many of the words of a sentence must be in the source


def sentences(report):
    """Cut the report into sentences, and keep the [1] with its sentence."""
    report = re.sub(r"([.!?])\s*((?:\[\d+\]\s*)+)", r" \2\1 ", report)
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", report) if len(words(s)) > 2]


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
        have = words(plain); share = len(have & words(text)) / len(have)
        out.append((share >= ENOUGH, s, f"{share:.0%} of the words are in the source"))
    return out
