"""Loads build_it/ears.py as a student does (first download included) and checks what it hears in the recorded questions."""
import json
import sys
import time
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "projects/jarvis-hindi/build_it"), str(ROOT / "studio")]
sys.modules["sounddevice"] = types.SimpleNamespace()                                             # this computer has no sound card
sys.modules["face"] = types.SimpleNamespace(state=lambda s: None, alive=lambda: None)
import clips  # noqa: E402
import ears  # noqa: E402
import soundfile as sf  # noqa: E402
from scipy.signal import resample_poly  # noqa: E402

MUST = ["सुन सकते", "समय", "टाइम", "चाँद", "घबराहट", "क्या है", "यूट"]
bad = 0
for word, line in zip(MUST, json.loads((ROOT / "studio/specs/pfa_jarvis_ask.json").read_text(encoding="utf-8"))["scenes"][0]["say"]):
    sound, rate = sf.read(str(ROOT / "studio/voice/pfa_jarvis_ask" / f"{clips.key('me', line['me'])}.opus"), dtype="float32")
    sound = resample_poly(sound if sound.ndim == 1 else sound.mean(1), 16000, rate).astype("float32")
    ears.record = lambda s=sound: s
    t = time.time()
    text = ears.listen()
    ok = word in text
    bad += not ok
    print("OK " if ok else "BAD", f"{time.time() - t:.1f} s", text, flush=True)
sys.exit(bool(bad))
