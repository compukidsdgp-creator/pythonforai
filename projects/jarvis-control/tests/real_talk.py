"""The talk of the video: the narrator's recorded commands go into the real Jarvis, and he answers in his own voice.
Files are opened in a practice folder, so we only write down what would be opened."""
import json
import subprocess
import sys
import tempfile
import time
import wave
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
STUDIO = HERE.parents[2] / "studio"
sys.path[:0] = [str(HERE.parent), str(HERE.parents[1] / "jarvis-hindi"), str(STUDIO)]
import clips
import ears
import hands
import jarvis
import jarvis_with_hands  # noqa: F401
import mouth
import sample_files

SPEC = json.loads((STUDIO / "specs/pfa_jarvis_control.json").read_text(encoding="utf-8"))
OUT = STUDIO / "voice/pfa_jarvis_control"
hands.HOME = Path(tempfile.mkdtemp())
sample_files.make(hands.HOME)
did = []
hands.show = lambda p: did.append(Path(p).name)
hands.start = lambda a: did.append(hands.APPS[a][0][0])
hands.player.play = lambda p: (did.append(Path(p).name), setattr(hands.player, "on", True))
hands.player.stop = lambda: did.append("stop") or True
load = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(f), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout, np.float32)
ears.to_text(np.zeros(16000, np.float32))
mouth.make("तैयार")
log, wrong = [], 0
for ask in ["जार्विस, मेरा रेज़्यूमे खोलो।", "जार्विस, मेरा रेज्यूमे खोलो।", "जार्विस, रिज़्यूमे खोलो।", "जार्विस, सेल्स रिपोर्ट खोलो।"]:
    f = OUT / (clips.key("rohit", ask) + ".opus")
    if f.exists():
        did.clear()
        heard = ears.to_text(load(f))
        print(json.dumps(dict(said="TRY " + ask, heard=heard, answer=hands.do(jarvis.called(heard) or ""), did=did), ensure_ascii=False), flush=True)
for scene in SPEC["scenes"]:
    for ask, reply in zip(scene["say"], scene["say"][1:]):
        if not (isinstance(reply, dict) and "jarvis" in reply):
            continue
        t0 = time.time()
        heard = ears.to_text(load(OUT / (clips.key("rohit", ask) + ".opus")))
        t1 = time.time()
        did.clear()
        question = jarvis.called(heard)
        answer = hands.do(question) if question else None
        t2 = time.time()
        sound, rate = mouth.make(reply["jarvis"])
        t3 = time.time()
        log.append(dict(said=ask, heard=heard, did=did[0] if did else None, answer=answer, hear=round(t1 - t0, 1), find=round(t2 - t1, 2), make=round(t3 - t2, 1)))
        print(json.dumps(log[-1], ensure_ascii=False), flush=True)
        wrong += answer != reply["jarvis"]
        if "चला रहा" in reply["jarvis"]:                          # in the video we also hear the song: our own tune
            with wave.open(str(hands.HOME / "Music/barish.wav")) as w:
                tune = np.frombuffer(w.readframes(int(w.getframerate() * 4)), np.int16) / 32768 * 1.1
                tune = np.interp(np.arange(0, len(tune), w.getframerate() / rate), np.arange(len(tune)), tune)
            tune[-rate:] *= np.linspace(1, 0, rate)
            sound = np.concatenate([sound, np.zeros(int(rate * .15)), tune])
        sf.write("a.wav", sound, rate)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "a.wav", "-c:a", "libopus", "-b:a", "64k", str(OUT / (clips.key("jarvis", reply["jarvis"]) + ".opus"))], check=True)
assert not wrong, f"{wrong} orders were not understood"
(HERE / "real_talk.json").write_text(json.dumps(dict(day=time.strftime("%d %b %Y"), ears=ears.MODEL, voice=mouth.VOICE, talk=log), ensure_ascii=False, indent=1), encoding="utf-8")
