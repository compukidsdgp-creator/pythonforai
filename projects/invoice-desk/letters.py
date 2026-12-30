"""Which letters can our PDF print? Asked before an invoice gets its number."""
import unicodedata
from functools import cache
from pathlib import Path

from fontTools.ttLib import TTFont

F = Path(__file__).with_name("fonts")


@cache
def letters():
    return {c for f in F.glob("*_400Regular.ttf") for c in TTFont(f).getBestCmap()}


def clean(t):
    """Takes smileys out. A letter that no font knows is an error: otherwise it would be missing in the PDF, and nobody is told."""
    t = "".join(c for c in t if ord(c) in letters() or unicodedata.category(c) not in ("So", "Sk", "Cf", "Mn", "Cn"))
    if no := {c for c in t if ord(c) not in letters() and not c.isspace()}:
        raise ValueError(f"The PDF has no font for these letters: {' '.join(sorted(no))}. Write them in English letters.")
    return " ".join(t.split())
