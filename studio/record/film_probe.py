"""Measures on Windows why the ears load slowly when the AI model is in memory. Films nothing."""
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "psutil"], check=True)
import psutil  # noqa: E402


def look(name):
    v = psutil.virtual_memory()
    top = sorted(psutil.process_iter(["name", "memory_info", "cpu_percent"]), key=lambda p: -(p.info["memory_info"].rss if p.info["memory_info"] else 0))[:4]
    time.sleep(1)
    print(name, f"free {v.available / 1e9:.1f} of {v.total / 1e9:.1f} GB, cpu {psutil.cpu_percent(1)}%", [(p.info["name"], round(p.info["memory_info"].rss / 1e9, 1), p.cpu_percent(0)) for p in top], flush=True)


LOAD = "import time;t=time.time();from faster_whisper import WhisperModel;a=time.time();m=WhisperModel(r'%s',device='cpu',compute_type='int8');b=time.time();import numpy as np;list(m.transcribe(np.zeros(48000,'float32'),language='hi')[0]);print('import',round(a-t,1),'load',round(b-a,1),'run',round(time.time()-b,1))" % (ROOT / "hindi-ears")
ears = lambda name, **e: print(name, subprocess.run([sys.executable, "-c", LOAD], env={**os.environ, **e}, capture_output=True, text=True).stdout.strip(), flush=True)
look("start")
ears("no AI model 1")
ears("no AI model 2")
subprocess.run(["ollama", "run", "gemma4:e2b", "नमस्ते", "--think=false"], capture_output=True, timeout=400)
look("AI model loaded")
ears("AI model loaded 1")
look("after")
ears("AI model loaded 2")
ears("AI model loaded, passive", OMP_WAIT_POLICY="PASSIVE")
time.sleep(20)
look("20 s later")
ears("20 s later")
subprocess.run(["ollama", "stop", "gemma4:e2b"])
time.sleep(5)
look("AI model stopped")
ears("AI model stopped")
