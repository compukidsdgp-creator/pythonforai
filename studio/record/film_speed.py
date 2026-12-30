"""Measures the waiting time of build_it on Windows, part by part. Films nothing."""
import json
import subprocess
import sys
import threading
import time
import types
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
KIT = ROOT / "projects/jarvis-hindi/build_it"
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "soundfile", "scipy"], check=True)
sys.path[:0] = [str(KIT), str(ROOT / "studio")]
sys.modules["face"] = types.SimpleNamespace(state=lambda s: MARK.append((s, time.time())), alive=lambda: None, show=lambda *a: None, clean=lambda t: t)
MARK = []
import clips  # noqa: E402
import soundfile as sf  # noqa: E402
from scipy.signal import resample_poly  # noqa: E402

t = time.time()
import ears  # noqa: E402
import mouth  # noqa: E402
import ollama  # noqa: E402

print(f"SPEED loading ears and mouth {time.time() - t:.1f}", flush=True)
mouth.sd = types.SimpleNamespace(play=lambda *a: None, wait=lambda: None)
RULE = {"role": "system", "content": "तुम्हारा नाम जार्विस है। आसान हिंदी में, दो छोटे वाक्यों में जवाब दो।"}
Q = [x["me"] for x in json.loads((ROOT / "studio/specs/pfa_jarvis_ask.json").read_text(encoding="utf-8"))["scenes"][0]["say"]]


def sound(q):
    s, r = sf.read(str(ROOT / "studio/voice/pfa_jarvis_ask" / f"{clips.key('me', q)}.opus"), dtype="float32")
    return resample_poly(s if s.ndim == 1 else s.mean(1), 16000, r).astype("float32")


def talk(name, q, awake):
    ears.record = lambda: sound(q)
    ears._woken = not awake
    a = time.time()
    text = ears.listen()
    b = time.time()
    answer = ollama.chat("gemma4:e2b", [RULE, {"role": "user", "content": text}], think=False)
    c = time.time()
    MARK.clear()
    mouth.say(answer["message"]["content"])
    first = next(x for s, x in MARK if s == "speaking") - c
    whole = time.time() - c
    print(f"SPEED {name}: hear {b - a:.1f}, think {c - b:.1f} (load {answer.load_duration / 1e9:.1f}, {answer.eval_count} words), first sentence {first:.1f}, whole voice {whole:.1f} | {answer['message']['content']}", flush=True)


stop = lambda: (subprocess.run(["ollama", "stop", "gemma4:e2b"], capture_output=True), time.sleep(6))
stop()
talk("cold, not woken", Q[3], False)
talk("warm", Q[4], False)
talk("warm", Q[5], False)
stop()
ears._woken = False
threading.Thread(target=ears._wake, daemon=True).start()       # the student needs about 6 seconds to ask
time.sleep(6)
talk("woken 6 s before", Q[3], False)
for n in (2, 4):
    t = time.time()
    r = ollama.chat("gemma4:e2b", [RULE, {"role": "user", "content": "चाँद क्यों चमकता है?"}], think=False, options={"num_thread": n})
    print(f"SPEED {n} threads: {time.time() - t:.1f} s, {r.eval_count / (r.eval_duration / 1e9):.1f} words a second, load {r.load_duration / 1e9:.1f}", flush=True)
