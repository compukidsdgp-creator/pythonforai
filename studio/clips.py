"""Narration clip names. A clip is named after its voice and exact text, so editing one line of a script only
needs that one line re-voiced; every unchanged line keeps its recording.

A spec line is either a string (spoken by the spec's narrator voice, e.g. "rohit") or {"me": "text"} (the owner's own
cloned voice, IndicF5 + recording set 2) — used for the greeting and the closing tip."""
import hashlib, json
from pathlib import Path


def line(item, default_voice):
    """→ (voice, text) for one entry of a scene's "say" list."""
    if isinstance(item, dict):
        (voice, text), = item.items()
        return voice, text
    return default_voice, item


def key(voice, text):
    return f"{voice}-" + hashlib.sha1(f"{voice}\n{text.strip()}".encode("utf-8")).hexdigest()[:12]


def items(spec):
    """Every (scene id, index, voice, text, clip key) in the spec, in order."""
    v = spec.get("voice", "rohit")
    for sc in spec["scenes"]:
        for i, it in enumerate(sc["say"]):
            voice, text = line(it, v)
            yield sc["id"], i, voice, text, key(voice, text)
    f = Path(__file__).resolve().parent / "reels" / f"{spec['id']}.json"         # the reels have their own short lines
    for r in json.loads(f.read_text(encoding="utf-8"))["reels"] if f.exists() else []:
        for i, it in enumerate(r.get("say", [])):
            voice, text = line(it, v)
            yield f"reel-{r['n']}", i, voice, text, key(voice, text)
