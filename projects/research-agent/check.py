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


def share(sentence, quote):
    """How many of the words that matter are in the quote? 0 to 1. A number that is not there means 0."""
    have = words(sentence)
    if any(n not in quote for n in re.findall(r"\d[\d,.]*\d|\d", sentence)): return 0
    return len(have & words(quote)) / len(have) if have else 0


def check(report, quotes):
    """quotes: the notes, in the order [1], [2], ... Returns [(ok, sentence, reason)]."""
    out = []
    for s in sentences(report):
        if s[-1] not in ".!?": s += "."
        numbers = [int(n) for box in re.findall(r"\[([\d, ]+)\]", s) for n in re.findall(r"\d+", box)]
        plain = re.sub(r"[\s,]*\[[\d, ]+\]", "", s)
        named = max((share(plain, quotes[n - 1]) for n in numbers if 0 < n <= len(quotes)), default=0)
        best = max(range(len(quotes)), key=lambda i: share(plain, quotes[i])) + 1
        if named < ENOUGH <= share(plain, quotes[best - 1]): numbers = [best]                 # right sentence, wrong number: Python repairs it
        fits = max(named, share(plain, quotes[best - 1]))
        mark = "".join(f"[{n}]" for n in dict.fromkeys(numbers))
        out.append((fits >= ENOUGH, f"{plain[:-1].rstrip()} {mark}{plain[-1]}" if fits >= ENOUGH else plain, f"{fits:.0%} of the words are in a quote"))
    return out
