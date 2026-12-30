"""Second measurement: Hindi ears that are small and good, and the memory the AI model needs. Runs on GitHub only."""
import json
import shutil
import subprocess
import time
from pathlib import Path

import numpy as np
import requests
from faster_whisper import WhisperModel
from huggingface_hub import HfApi, snapshot_download

ROOT = Path(__file__).resolve().parents[3]
CLIPS = sorted((ROOT / "studio/voice/pfa_jarvis_ask").glob("me-*.opus"))
TALK = "नमस्ते जार्विस। अभी समय क्या हुआ है? टाइम बताओ। आज मौसम कैसा है?"
api, seen = HfApi(), {}
for q in ("whisper hindi ct2", "whisper hindi faster", "faster-whisper hindi", "whisper-hindi ctranslate2", "whisper-hindi-small", "whisper-small-hi", "whisper hindi small ct2", "whisper hindi turbo", "whisper-hindi2hinglish"):
    for m in api.list_models(search=q, limit=40, full=True):
        files = [s.rfilename for s in m.siblings or []]
        lic = next((t[8:] for t in m.tags or [] if t.startswith("license:")), "?")
        seen[m.id] = (("CT2 " if "model.bin" in files else "    ") + f"{lic:14} {m.downloads:>7} {m.id}")
print("\n".join("MODEL " + v for v in sorted(seen.values(), reverse=True)[:70]), flush=True)


def sound(f):
    raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", str(f), "-af", "apad=pad_dur=1", "-f", "f32le", "-ac", "1", "-ar", "16000", "-"])
    return np.frombuffer(raw, np.float32)


sounds = [sound(f) for f in CLIPS]


def test(name, path, **k):
    m = WhisperModel(path, device="cpu", compute_type="int8")
    for hint in (None, TALK):
        for f, s in zip(CLIPS, sounds):
            t = time.time()
            parts, _ = m.transcribe(s, language="hi", initial_prompt=hint, condition_on_previous_text=False, vad_filter=True, **k)
            text = " ".join(p.text.strip() for p in parts)
            print("EARS", json.dumps(dict(model=name, hint=bool(hint), clip=f.stem[-4:], text=text, s=round(time.time() - t, 1)), ensure_ascii=False), flush=True)


for size in ("small", "medium", "large-v3-turbo"):
    test(size + " beam1", size, beam_size=1)
subprocess.run(["pip", "install", "-q", "transformers", "torch", "--extra-index-url", "https://download.pytorch.org/whl/cpu"], check=True)
for repo in ("vasista22/whisper-hindi-small", "vasista22/whisper-hindi-base", "vasista22/whisper-hindi-medium", "ARTPARK-IISc/whisper-small-vaani-hindi"):
    try:
        out = Path("/tmp") / repo.replace("/", "_")
        src = snapshot_download(repo, ignore_patterns=["*.h5", "*.msgpack", "runs/*"])
        subprocess.run(["ct2-transformers-converter", "--model", src, "--output_dir", str(out), "--quantization", "int8", "--force"], check=True)
        for x in ("tokenizer.json", "preprocessor_config.json"):
            if (Path(src) / x).exists():
                shutil.copy(Path(src) / x, out / x)
        if not (out / "tokenizer.json").exists():
            from transformers import WhisperTokenizerFast
            size = repo.split("-")[-1] if "vaani" not in repo else "small"
            WhisperTokenizerFast.from_pretrained("openai/whisper-" + size).save_pretrained(out)
        print("SIZE", repo, sum(f.stat().st_size for f in out.iterdir()) // 1000000, "MB", flush=True)
        test(repo + " beam5", str(out))
        test(repo + " beam1", str(out), beam_size=1)
    except Exception as e:
        print("FAIL", repo, repr(e)[:400], flush=True)
for model in ("gemma4:e2b", "gemma3:4b"):
    subprocess.run(["ollama", "pull", model], capture_output=True)
    requests.post("http://localhost:11434/api/chat", json={"model": model, "messages": [{"role": "user", "content": "नमस्ते"}], "stream": False, "think": False} if "4:" in model else {"model": model, "messages": [{"role": "user", "content": "नमस्ते"}], "stream": False}, timeout=300)
    print("MEM", subprocess.check_output(["ollama", "ps"], text=True), subprocess.check_output(["ollama", "list"], text=True), subprocess.check_output("ps -eo rss,comm,args --sort=-rss | head -4 | cut -c1-160; free -m", shell=True, text=True), flush=True)
    subprocess.run(["ollama", "stop", model])
