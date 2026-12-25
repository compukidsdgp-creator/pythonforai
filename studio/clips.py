"""Narration clip names. A clip is named after its voice and exact text, so editing one line of a script only
needs that one line re-voiced; every unchanged line keeps its recording.

A spec line is either a string (spoken by the spec's narrator voice, e.g. "rohit") or {"me": "text"} (the owner's own
cloned voice, IndicF5 + recording set 2) — used for the greeting and the closing tip."""
import hashlib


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
    for sh in spec.get("shorts", []):            # spoken hooks of the Shorts cut from this video (shorts.py)
        for i, it in enumerate(sh.get("say", [])):
            voice, text = line(it, v)
            yield f"short-{sh['kind']}", i, voice, text, key(voice, text)
