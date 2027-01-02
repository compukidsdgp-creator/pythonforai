"""How well does the AI of build_it sort? Our 30 enquiries and the ten of the video, with our own answer beside it."""
import json, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(HERE / "build_it"), str(HERE)]
import importlib.util
spec = importlib.util.spec_from_file_location("old", HERE / "practice.py"); old = importlib.util.module_from_spec(spec); spec.loader.exec_module(old)
spec = importlib.util.spec_from_file_location("kit", HERE / "build_it/practice.py"); kit = importlib.util.module_from_spec(spec); spec.loader.exec_module(kit)
import ai
KIT = ["warm", "hot", "cold", "warm", "cold", "warm", "hot", "cold", "warm", "hot"]
jobs = [(t, h) for t, _, h in old.LEADS] + [(n, h) for (_, n), h in zip(kit.PEOPLE, KIT)] + [("Behen ki shaadi hai, 10 March se pehle 8 lehenga chahiye", "hot")]
for model in sys.argv[1:] or [ai.MODEL]:
    ai.MODEL = model; ai.MEMORY.unlink(missing_ok=True); ai.sort("hello"); good = 0; took = []
    for text, want in jobs:
        t = time.time(); got = ai.sort(text); took.append(time.time() - t); good += got == want
        print(model, "OK " if got == want else "BAD", got, "/", want, "|", text, round(took[-1], 1), flush=True)
    print("RESULT", model, good, "of", len(jobs), "seconds", round(sum(took) / len(took), 1), flush=True)
