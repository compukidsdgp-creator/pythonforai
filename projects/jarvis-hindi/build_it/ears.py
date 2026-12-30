"""Ears, ready to use:  text = ears.listen()
It records until you stop talking, and turns the speech into Hindi text on this computer. Read it later, you do not need to change it."""
import sys
import threading
from pathlib import Path

import numpy as np
import requests
import sounddevice as sd
from faster_whisper import WhisperModel

import face

RATE, BLOCK = 16000, 1600        # 16,000 numbers a second, in pieces of 0.1 second
# Whisper "small", trained with about 700 hours of Hindi by ARTPARK at IISc Bangalore (Apache 2.0), made small and fast for this program
BASE = "https://github.com/compukidsdgp-creator/pythonforai/releases/download/hindi-ears-v1/"
FOLDER = Path(__file__).resolve().parent / "models" / "hindi-ears"
HINT = ""                        # names and words that you often say, for example "जार्विस, पाइथन"
face.state("loading")
print("Ears are loading ...")
for name in ("config.json", "preprocessor_config.json", "tokenizer.json", "vocabulary.json", "model.bin"):
    if not (FOLDER / name).exists():                           # only the first time
        FOLDER.mkdir(parents=True, exist_ok=True)
        print(f"Downloading {name} ...")
        try:
            with requests.get(BASE + name, stream=True, timeout=60) as r, open(FOLDER / (name + ".part"), "wb") as out:
                r.raise_for_status()
                for piece in r.iter_content(1 << 20):
                    out.write(piece)
        except requests.RequestException as e:
            raise SystemExit(f"The download stopped ({type(e).__name__}). Check the internet and run this again.")
        (FOLDER / (name + ".part")).rename(FOLDER / name)
_woken = False
_model = WhisperModel(str(FOLDER), device="cpu", compute_type="int8")


def record():
    said, quiet = [], 0
    with sd.InputStream(samplerate=RATE, channels=1, dtype="float32", blocksize=BLOCK) as mic:
        loud = lambda b: float(np.sqrt(np.mean(b ** 2)))
        room = min(0.02, float(np.median([loud(mic.read(BLOCK)[0]) for _ in range(5)])))      # how loud is the empty room?
        face.state("listening")
        print("Listening ...")
        waited = 0
        while quiet < 12 and len(said) < 150:                  # a good second of silence, or 15 seconds in all
            block = mic.read(BLOCK)[0][:, 0].copy()
            face.alive()                                       # window closed: stop
            if loud(block) > max(room * 2, 0.005):
                said.append(block)
                quiet = 0
            elif said:
                said.append(block)
                quiet += 1
            else:
                waited += 1
                if waited == 120:                              # 12 seconds and nothing at all
                    face.show("Jarvis", "मुझे आवाज़ नहीं आ रही। माइक और उसकी permission जाँचिए।")
    face.state("thinking")
    return np.concatenate(said)


def _wake():
    """The AI model needs time to come into memory. This starts it while you ask your first question."""
    try:
        sys.modules["ollama"].chat("gemma4:e2b", [])
    except Exception:                                          # your own ollama.chat() shows the reason
        pass


def listen():
    global _woken
    if "ollama" in sys.modules and not _woken:
        _woken = True
        threading.Thread(target=_wake, daemon=True).start()
    while True:                                                # a cough or a door gives no words: listen again
        parts, _ = _model.transcribe(record(), language="hi", initial_prompt=HINT or None, condition_on_previous_text=False, vad_filter=True)
        text = " ".join(p.text.strip() for p in parts).strip()
        if text:
            return text
