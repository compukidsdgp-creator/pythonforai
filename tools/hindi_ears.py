"""Makes the small, fast version of the Hindi ears (ARTPARK-IISc/whisper-small-vaani-hindi, Apache 2.0) for projects/jarvis-hindi/build_it:  python tools/hindi_ears.py <folder>"""
import subprocess
import sys
from pathlib import Path

from huggingface_hub import snapshot_download
from transformers import WhisperFeatureExtractor, WhisperTokenizerFast

out = Path(sys.argv[1])
src = snapshot_download("ARTPARK-IISc/whisper-small-vaani-hindi", ignore_patterns=["*.h5", "*.msgpack", "runs/*", "*.bin"] )
if not any(Path(src).glob("*.safetensors")):
    src = snapshot_download("ARTPARK-IISc/whisper-small-vaani-hindi", ignore_patterns=["*.h5", "*.msgpack", "runs/*"])
subprocess.run([str(Path(sys.executable).parent / "ct2-transformers-converter"), "--model", src, "--output_dir", str(out), "--quantization", "int8", "--force"], check=True)
WhisperTokenizerFast.from_pretrained("openai/whisper-small").save_pretrained(out)
WhisperFeatureExtractor.from_pretrained("openai/whisper-small").save_pretrained(out)
for f in sorted(out.iterdir()):
    if f.name not in ("config.json", "preprocessor_config.json", "tokenizer.json", "vocabulary.json", "model.bin"):
        f.unlink()
    else:
        print(f.name, f.stat().st_size)
