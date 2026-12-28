"""Mouth: Kokoro, an open voice model, turns Hindi text into speech on this laptop."""
from pathlib import Path

import requests

BASE = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
FILES = ("kokoro-v1.0.onnx", "voices-v1.0.bin")
FOLDER = Path("models")
VOICE = "hm_omega"              # hm_omega, hm_psi (male), hf_alpha, hf_beta (female)
_voice = None


def download():
    """The voice files are downloaded once."""
    FOLDER.mkdir(exist_ok=True)
    for name in FILES:
        f = FOLDER / name
        if f.exists():
            continue
        print(f"Downloading {name} (only the first time) …")
        with requests.get(BASE + name, stream=True, timeout=60) as r:
            r.raise_for_status()
            part = f.with_suffix(".part")
            with part.open("wb") as out:
                for piece in r.iter_content(1 << 20):
                    out.write(piece)
            part.rename(f)


def make(text):
    """→ (sound, rate)"""
    global _voice
    if _voice is None:
        from kokoro_onnx import Kokoro
        download()
        _voice = Kokoro(str(FOLDER / FILES[0]), str(FOLDER / FILES[1]))
    return _voice.create(text, voice=VOICE, speed=1.0, lang="hi")


def say(text):
    import sounddevice as sd
    sound, rate = make(text)
    sd.play(sound, rate)
    sd.wait()                   # wait, or Jarvis would hear his own voice
