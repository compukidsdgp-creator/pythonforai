import json, re, subprocess, sys, time
from difflib import SequenceMatcher
from pathlib import Path
sys.path.insert(0, "../../studio")
import clips as C
from faster_whisper import WhisperModel
import numpy as np
R = Path("../../studio")
wav = lambda f: np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',str(f),'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True,check=True).stdout,np.float32)
# 1 real recordings of Hindi sentences (our own narrators): how well do the model sizes hear them?
L = []
for sid in ("pfa_weather_alert", "pfa_excel_auto", "pfa_person_alert"):
    f = R / f"specs/{sid}.json"
    if not f.exists(): continue
    for sc, i, v, t, k in C.items(json.loads(f.read_text())):
        c = R / f"voice/{sid}/{k}.opus"
        if c.exists() and 25 < len(t) < 90: L.append((str(c), t, v))
L = L[::max(1, len(L) // 16)][:16]
norm = lambda s: re.sub(r"[^\u0900-\u097F0-9a-zA-Z ]", "", s.replace("़", "")).split()
for size in ("tiny", "base", "small", "medium"):
    m = WhisperModel(size, device="cpu", compute_type="int8"); t0 = time.time(); s = 0
    for c, t, v in L:
        p, _ = m.transcribe(wav(c), language="hi", condition_on_previous_text=False, vad_filter=True); h = " ".join(x.text.strip() for x in p)
        a = SequenceMatcher(None, norm(t), norm(h)).ratio(); s += a
        if size in ("tiny", "small") and c in [x[0] for x in L[:4]]: print("   ", size, "|", t, "→", h)
    print("EAR", size, "match", round(s / len(L), 2), "sec/clip", round((time.time() - t0) / len(L), 2), flush=True)
m = WhisperModel("small", device="cpu", compute_type="int8")
n = 0
for c, t, v in L:                                         # 2 without language=hi
    p, info = m.transcribe(wav(c), condition_on_previous_text=False); h = " ".join(x.text.strip() for x in p)
    if info.language != "hi": n += 1; print("LANG", info.language, round(info.language_probability, 2), "|", t[:50], "→", h[:80])
print("wrong language:", n, "of", len(L))
# 3 voices: speak, then hear again
import mouth, ears, jarvis
for q in ("जार्विस, अभी समय क्या हुआ है?", "जार्विस, आज मौसम कैसा है?", "जार्विस, नोट करो कि कल फ़ीस जमा करनी है।", "जार्विस, यूट्यूब खोलो।", "जार्विस, आसमान नीला क्यों दिखता है?", "जार्विस, मुझे एक आसान कहानी सुनाओ।"):
    for v in ("hf_alpha", "hm_psi"):
        mouth.VOICE = v; t0 = time.time(); a, sr = mouth.make(q); t1 = time.time()
        import soundfile as sf; sf.write("q.wav", a, sr); h = ears.to_text(wav("q.wav")); print("HEAR", v, "|", q, "→", h, "| called:", jarvis.called(h), "| make", round(t1 - t0, 1), "s for", round(len(a) / sr, 1), "s, hear", round(time.time() - t1, 1), flush=True)
# 4 brain
import brain
for model in ("gemma3:1b", "gemma3:4b", "qwen3.5:4b"):
    r = subprocess.run(["ollama", "pull", model], capture_output=True, text=True); print("PULL", model, r.returncode, r.stderr[-100:].strip() if r.returncode else ""); brain.MODEL = model
    for q in ("आसमान नीला क्यों दिखता है?", "पाइथन क्या है?", "परीक्षा से पहले घबराहट हो तो क्या करूँ?", "भारत की राजधानी क्या है?", "कल मेरे शहर में क्या हुआ?", "और थोड़ा आसान करके बताओ।"):
        t0 = time.time(); a = brain.think(q); print("BRAIN", model, round(time.time() - t0, 1), "s |", q, "→", a, flush=True)
    brain.memory.clear()
print(subprocess.run(["ollama", "list"], capture_output=True, text=True).stdout)
