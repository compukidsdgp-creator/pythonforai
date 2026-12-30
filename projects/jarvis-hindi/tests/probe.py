"""Third measurement: ready-made Hindi ears, and the rule for the AI. Runs on GitHub only."""
import json
import subprocess
import time
from pathlib import Path

import numpy as np
import requests
from faster_whisper import WhisperModel
from huggingface_hub import HfApi

ROOT = Path(__file__).resolve().parents[3]
CLIPS = sorted((ROOT / "studio/voice/pfa_jarvis_ask").glob("me-*.opus")) + sorted((ROOT / "studio/voice/pfa_jarvis").glob("rohit-*.opus"))[:0]
api = HfApi()
for q in ("vaani hindi", "vaani", "whisper-small-vaani", "whisper-small hindi ct2", "faster-whisper-small-hi"):
    for m in api.list_models(search=q, limit=60, full=True):
        files = [s.rfilename for s in m.siblings or []]
        if "whisper" in m.id.lower() and ("model.bin" in files or "vaani" in m.id.lower()):
            print("MODEL", "CT2" if "model.bin" in files else "   ", m.gated, [t for t in m.tags if t.startswith("license")], m.id, flush=True)
subprocess.run(["ollama", "pull", "gemma4:e2b"], capture_output=True)


def sound(f):
    raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", str(f), "-af", "apad=pad_dur=1", "-f", "f32le", "-ac", "1", "-ar", "16000", "-"])
    return np.frombuffer(raw, np.float32)


sounds = [sound(f) for f in CLIPS]
for name in ("collabora/faster-whisper-small-hindi", "collabora/faster-whisper-medium-hindi", "Ritik1825/whisper-small-hi", "bjollans/whisper-large-v3-vaani-hindi-ct2"):
    try:
        m = WhisperModel(name, device="cpu", compute_type="int8")
        for f, s in zip(CLIPS, sounds):
            t = time.time()
            parts, _ = m.transcribe(s, language="hi", condition_on_previous_text=False, vad_filter=True)
            text = " ".join(p.text.strip() for p in parts)
            print("EARS", json.dumps(dict(model=name, hint=False, clip=f.stem[-4:], text=text, s=round(time.time() - t, 1)), ensure_ascii=False), flush=True)
    except Exception as e:
        print("FAIL", name, repr(e)[:300], flush=True)
RULES = {
    "plain": "तुम्हारा नाम जार्विस है। आसान हिंदी में, दो छोटे वाक्यों में जवाब दो।",
    "teacher": "तुम जार्विस हो, मेरे पाइथन टीचर। आसान हिंदी में एक छोटी मिसाल से समझाओ, फिर एक छोटा सवाल पूछो। कुल तीन छोटे वाक्य।",
}
ASK = ["जार्विस चाँद क्यों चमकता है", "जार्विस परीक्षा से पहले घबराहट होती है क्या करूँ", "जार्विस पैथन क्या है", "जार्विस पाइथन में लूप क्या होता है", "जार्विस पाइथन में लिस्ट क्या होती है", "जार्विस आसमान नीला क्यों दिखता है"]
for name, rule in RULES.items():
    for q in ASK:
        for _ in range(3):
            t = time.time()
            r = requests.post("http://localhost:11434/api/chat", json={"model": "gemma4:e2b", "think": False, "stream": False, "messages": [{"role": "system", "content": rule}, {"role": "user", "content": q}]}, timeout=300).json()
            print("BRAIN", json.dumps(dict(rule=name, q=q, a=r["message"]["content"], s=round(time.time() - t, 1)), ensure_ascii=False), flush=True)
