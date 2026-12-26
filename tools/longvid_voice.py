"""Hindi narration for long videos (AI4Bharat Indic Parler-TTS, voice Rohit). GitHub Actions only.
    python3 tools/longvid_voice.py <spec id> <shard> <shards>   → out/<spec>/<clip key>.wav
Only lines with no clip yet in studio/voice/<spec>/ are voiced (clip names come from studio/clips.py), so a script
edit re-voices just the changed lines. Lines in the owner's own voice ({"me": …}) are left to the IndicF5 workflow.
"""
import json, sys
from pathlib import Path
import soundfile as sf
import torch
from parler_tts import ParlerTTSForConditionalGeneration
from transformers import AutoTokenizer
ROOT = Path(__file__).resolve().parent.parent
sid, shard, shards = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
spec = json.loads((ROOT / "studio" / "specs" / f"{sid}.json").read_text(encoding="utf-8"))
DESC = ("Rohit speaks with a clear, confident and expressive tone at a moderate pace, like a friendly teacher explaining "
        "to students. The recording is very clear with no background noise.")
sys.path.insert(0, str(ROOT / "studio"))
import clips as C
have = {f.stem for f in (ROOT / "studio" / "voice" / sid).glob("*.*")}
items = list(dict.fromkeys((k, t) for _, _, v, t, k in C.items(spec) if v == "rohit" and k not in have))
print(f"[voice] {sid}: {len(items)} new line(s) to voice", flush=True)
items = items[shard::shards]
mid = "ai4bharat/indic-parler-tts"
model = ParlerTTSForConditionalGeneration.from_pretrained(mid)
tok = AutoTokenizer.from_pretrained(mid)
dtok = AutoTokenizer.from_pretrained(model.config.text_encoder._name_or_path)
out = ROOT / "out" / sid
out.mkdir(parents=True, exist_ok=True)
d = dtok(DESC, return_tensors="pt")
for k, text in items:
    torch.manual_seed(7)
    p = tok(text, return_tensors="pt")
    with torch.no_grad():
        a = model.generate(input_ids=d.input_ids, attention_mask=d.attention_mask,
                           prompt_input_ids=p.input_ids, prompt_attention_mask=p.attention_mask)
    sf.write(out / f"{k}.wav", a.cpu().numpy().squeeze(), model.config.sampling_rate)
    print("[ok]", k, flush=True)
