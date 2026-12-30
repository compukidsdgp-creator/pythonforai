"""Measures ears and brain for "build it with me": what is heard, what is answered, how long it takes. Runs on GitHub only."""
import json
import subprocess
import time
from pathlib import Path

import numpy as np
import requests
from faster_whisper import WhisperModel

ROOT = Path(__file__).resolve().parents[3]
CLIPS = sorted((ROOT / "studio/voice/pfa_jarvis_ask").glob("me-*.opus"))
HINTS = {"none": None, "words": "जार्विस, समय, टाइम, तारीख, मौसम", "talk": "नमस्ते जार्विस। अभी समय क्या हुआ है? टाइम बताओ। आज मौसम कैसा है?"}
out = {"ears": [], "brain": []}


def sound(f):
    raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", str(f), "-af", "apad=pad_dur=1", "-f", "f32le", "-ac", "1", "-ar", "16000", "-"])
    return np.frombuffer(raw, np.float32)


sounds = [sound(f) for f in CLIPS]
for size in ("small", "medium", "large-v3-turbo"):
    m = WhisperModel(size, device="cpu", compute_type="int8")
    for name, hint in HINTS.items():
        for f, s in zip(CLIPS, sounds):
            t = time.time()
            parts, _ = m.transcribe(s, language="hi", initial_prompt=hint, condition_on_previous_text=False, vad_filter=True)
            text = " ".join(p.text.strip() for p in parts)
            row = dict(model=size, hint=name, clip=f.stem[-4:], text=text, s=round(time.time() - t, 1))
            out["ears"].append(row)
            print("EARS", json.dumps(row, ensure_ascii=False), flush=True)
    del m

RULES = {
    "short": "दो छोटे वाक्यों में, आसान हिंदी में जवाब दो: ",
    "name": "तुम्हारा नाम जार्विस है। एक छोटे वाक्य में, आसान हिंदी में जवाब दो: ",
    "spell": "तुम जार्विस हो, मेरे दोस्त। सवाल की स्पेलिंग ग़लत हो सकती है, मतलब समझो। आसान हिंदी में दो छोटे वाक्यों में जवाब दो।",
}
ASK = ["जार्विस चान्त क्यो चमक्ता है", "जार्विस, चाँद क्यों चमकता है?", "जार्विस परिक्सा से पहले गव्राहत होती है क्या करूूू", "जार्विस, परीक्षा से पहले घबराहट होती है, क्या करूँ?", "जार्विस, पाइथन क्या है?"]
for model in ("gemma3:4b", "gemma3:1b", "gemma4:e2b"):
    if subprocess.run(["ollama", "pull", model], capture_output=True).returncode:
        print("no model", model)
        continue
    for name, rule in RULES.items():
        for q in ASK:
            msgs = [{"role": "system", "content": rule}, {"role": "user", "content": q}] if name == "spell" else [{"role": "user", "content": rule + q}]
            t = time.time()
            body = {"model": model, "messages": msgs, "stream": False}
            if model.startswith("gemma4"):
                body["think"] = False
            r = requests.post("http://localhost:11434/api/chat", json=body, timeout=300).json()
            row = dict(model=model, rule=name, q=q, a=r.get("message", {}).get("content", str(r)), s=round(time.time() - t, 1), load=round(r.get("load_duration", 0) / 1e9, 1), tokens=r.get("eval_count"))
            out["brain"].append(row)
            print("BRAIN", json.dumps(row, ensure_ascii=False), flush=True)
    subprocess.run(["ollama", "stop", model])
(Path(__file__).parent / "build_it_probe.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
