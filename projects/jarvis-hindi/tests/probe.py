import json, re, subprocess, sys, time
from difflib import SequenceMatcher
from pathlib import Path
import numpy as np, soundfile as sf
sys.path.insert(0, "../../studio")
import clips as C, mouth
from faster_whisper import WhisperModel
R = Path("../../studio")
wav = lambda f: np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',str(f),'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True,check=True).stdout,np.float32)
Q = ["जार्विस, अभी समय क्या हुआ है?", "जार्विस, टाइम बताओ।", "जार्विस, आज मौसम कैसा है?", "जार्विस, आज तारीख़ क्या है?", "जार्विस, नोट करो कि कल फ़ीस जमा करनी है।", "जार्विस, मेरे नोट सुनाओ।", "जार्विस, यूट्यूब खोलो।", "जार्विस, गूगल खोलो।", "जार्विस, आसमान नीला क्यों दिखता है?", "जार्विस, पाइथन क्या है?", "जार्विस, परीक्षा से पहले घबराहट हो तो क्या करूँ?", "मम्मी, खाना कब बनेगा?"]
A = []
for q in Q:
    for v in ("hf_alpha", "hm_psi"):
        mouth.VOICE = v; a, sr = mouth.make(q); sf.write("q.wav", a, sr); A.append((q, wav("q.wav")))
L = []
for sid in ("pfa_weather_alert", "pfa_excel_auto"):
    for sc, i, v, t, k in C.items(json.loads((R / f"specs/{sid}.json").read_text())):
        c = R / f"voice/{sid}/{k}.opus"
        if c.exists() and 25 < len(t) < 90: L.append((t, wav(c)))
L = L[::max(1, len(L) // 14)][:14]
norm = lambda s: re.sub(r"[^\u0900-\u097F0-9a-zA-Z ]", "", s.replace("़", "").replace("ँ", "ं")).strip()
VOCAB = "जार्विस, अभी समय क्या हुआ है? मौसम, तारीख़, टाइम। नोट करो। यूट्यूब, गूगल, गिटहब खोलो।"
for size, prompt, name in (("small", None, "small"), ("small", VOCAB, "small+words"), ("medium", VOCAB, "medium+words"), ("large-v3-turbo", VOCAB, "turbo+words"), ("collabora/faster-whisper-base-hindi", None, "base-hindi"), ("collabora/faster-whisper-small-hindi", None, "small-hindi"), ("collabora/faster-whisper-base-hindi", VOCAB, "base-hindi+words")):
    try: m = WhisperModel(size, device="cpu", compute_type="int8")
    except Exception as e: print("MODEL", name, "not found", type(e).__name__, flush=True); continue
    for tag, S in (("commands", A), ("narration", L)):
        t0 = time.time(); s = 0
        for t, a in S:
            p, _ = m.transcribe(a, language="hi", initial_prompt=prompt, condition_on_previous_text=False, vad_filter=True); h = " ".join(x.text.strip() for x in p)
            r = SequenceMatcher(None, norm(t), norm(h)).ratio(); s += r
            if tag == "commands" and norm(t) != norm(h): print("DIFF", name, "|", t, "→", h)
        print("EAR", name, tag, "letters", round(s / len(S), 3), "sec", round((time.time() - t0) / len(S), 1), flush=True)
