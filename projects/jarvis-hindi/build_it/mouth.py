"""Mouth, ready to use:  mouth.say("नमस्ते")
Kokoro, an open voice model, speaks Hindi on this computer. Read it later, you do not need to change it."""
import re
from pathlib import Path

import requests
import sounddevice as sd
from kokoro_onnx import Kokoro

import face

BASE = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
FOLDER = Path(__file__).resolve().parent / "models"
VOICE = "hm_omega"               # hm_omega, hm_psi (male), hf_alpha, hf_beta (female)


face.state("loading")


def _file(name):
    f = FOLDER / name
    if not f.exists():                                         # only the first time
        print(f"Downloading {name} ...")
        FOLDER.mkdir(exist_ok=True)
        with requests.get(BASE + name, stream=True, timeout=60) as r, open(f.with_suffix(".part"), "wb") as out:
            r.raise_for_status()
            for piece in r.iter_content(1 << 20):
                out.write(piece)
        f.with_suffix(".part").rename(f)
    return str(f)


_voice = Kokoro(_file("kokoro-v1.0.onnx"), _file("voices-v1.0.bin"))


def say(text):
    text = re.sub(r"[*#_`>~]|[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]", " ", text)      # no stars and smileys: they cannot be spoken
    sound, rate = _voice.create(text, voice=VOICE, lang="hi")
    face.state("speaking")
    sd.play(sound, rate)
    sd.wait()                                                  # wait, or Jarvis hears himself
    face.state("thinking")
