"""Ears, ready to use:  text = ears.listen()
It records until you stop talking, and turns the speech into Hindi text on this computer. Read it later, you do not need to change it."""
import numpy as np
import sounddevice as sd
from faster_whisper import WhisperModel

import face

RATE, BLOCK = 16000, 1600        # 16,000 numbers a second, in pieces of 0.1 second
HINT = ""                        # words that you often say. Try it: "जार्विस, समय, टाइम, मौसम"
face.state("loading")
print("Ears are loading ...")
_model = WhisperModel("small", device="cpu", compute_type="int8")


def record():
    said, quiet = [], 0
    with sd.InputStream(samplerate=RATE, channels=1, dtype="float32", blocksize=BLOCK) as mic:
        loud = lambda b: float(np.sqrt(np.mean(b ** 2)))
        room = min(0.02, float(np.median([loud(mic.read(BLOCK)[0]) for _ in range(5)])))      # how loud is the empty room?
        face.state("listening")
        print("Listening ...")
        while quiet < 10 and len(said) < 150:                  # one second of silence, or 15 seconds in all
            block = mic.read(BLOCK)[0][:, 0].copy()
            if loud(block) > max(room * 3, 0.01):
                said.append(block)
                quiet = 0
            elif said:
                said.append(block)
                quiet += 1
    face.state("thinking")
    return np.concatenate(said)


def listen():
    while True:                                                # a cough or a door gives no words: listen again
        parts, _ = _model.transcribe(record(), language="hi", initial_prompt=HINT or None, condition_on_previous_text=False, vad_filter=True)
        text = " ".join(p.text.strip() for p in parts).strip()
        if text:
            return text
