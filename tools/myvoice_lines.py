"""Owner's own voice (AI4Bharat IndicF5, recording set 2) for the {"me": …} lines of a long-video spec. GitHub only.
    python3 tools/myvoice_lines.py <spec id>   → out/<spec>/<clip key>.wav for every "me" line with no clip yet
The reference recording is decrypted by the workflow and never saved; only the finished narration lines (which are
published in the video anyway) are kept."""
import json
import sys
from pathlib import Path
import numpy as np
import soundfile as sf
from transformers import AutoModel

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "studio"))
import clips as C

sid = sys.argv[1]
spec = json.loads((ROOT / "studio" / "specs" / f"{sid}.json").read_text(encoding="utf-8"))
cfg = json.loads((ROOT / "studio" / "myvoice" / "test.json").read_text(encoding="utf-8"))
REF = "ref2"                                       # owner's pick, 21 Dec 2026 ("set 2 sounds better")
have = {f.stem for f in (ROOT / "studio" / "voice" / sid).glob("*.*")}
todo = [(k, t) for _, _, v, t, k in C.items(spec) if v == "me" and k not in have]
print(f"[myvoice] {sid}: {len(todo)} line(s)", flush=True)
if todo:
    model = AutoModel.from_pretrained("ai4bharat/IndicF5", trust_remote_code=True, low_cpu_mem_usage=False)
    out = ROOT / "out" / sid
    out.mkdir(parents=True, exist_ok=True)
    for k, text in todo:
        a = np.asarray(model(text, ref_audio_path=str(ROOT / "ref" / f"{REF}.wav"), ref_text=cfg["refs"][REF]))
        if a.dtype == np.int16:
            a = a.astype(np.float32) / 32768.0
        sf.write(out / f"{k}.wav", a.astype(np.float32), 24000)
        print("[ok]", k, round(len(a) / 24000, 1), "s", flush=True)
