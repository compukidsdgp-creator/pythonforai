"""Listens to recorded lines with Whisper and compares them with the script. Prints the ones that differ most.
    python3 tools/voice_check.py <id> ...      (GitHub Actions: voice-check.yml)"""
import difflib, json, re, subprocess, sys
import numpy as np
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "studio"))
import clips as C
from faster_whisper import WhisperModel
m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
import os; ONLY = os.environ.get("ONLY_CLIPS", "").split()          # check only these clip names
plain = lambda s: re.sub(r"[^\u0904-\u0939\u0958-\u0961]", "", s.replace("़", ""))      # consonants and vowels only: spelling varies, sounds do not
for vid in sys.argv[1:]:
    spec = json.loads((ROOT / "studio/specs" / f"{vid}.json").read_text(encoding="utf-8")); rows = []
    for sc, i, voice, text, key in C.items(spec):
        f = ROOT / "studio/voice" / vid / f"{key}.opus"
        if not f.exists() or (ONLY and key not in ONLY): continue
        seg, _ = m.transcribe(np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(f), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout, np.float32), language="hi", beam_size=5); got = " ".join(s.text.strip() for s in seg)
        rows.append((difflib.SequenceMatcher(None, plain(text), plain(got)).ratio(), sc, i + 1, text, got))
    print(f"## {vid}: {len(rows)} lines")
    for r, sc, i, t, g in sorted(rows):
        if ONLY or r < .9 or sc.startswith("reel-"): print(f"{r:.2f} {sc} line {i}\n   script: {t}\n   heard:  {g}")
