"""How well does the AI of build_it pick? Our 40 messages, with the four answers of the video (the other three answers of the shop are 0 = a person here)."""
import sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(HERE / "build_it"), str(HERE / "build_it/steps"), str(HERE / "tests")]
import ai
from messages import MESSAGES
from step3_ai import ANSWERS
T = {1: "opening hours", 3: "price of a kurta", 5: "delivery", 6: "exchange"}
MORE = [("Kal wala kurta fata hua nikla", None), ("Kurta phata hua hai, paise wapas karo", None), ("Sunday ko dukan khuli hai?", "opening hours"), ("ghar bhej doge?", "delivery"), ("kurte ka daam?", "price of a kurta")]
for model in sys.argv[1:] or [ai.MODEL]:
    ai.MODEL = model; ai.pick("hello", ANSWERS); good, took, n = 0, [], 0
    for text, want in [(t, T.get(k)) for t, k in MESSAGES] + MORE:
        t = time.time(); got = ai.pick(text, ANSWERS); took.append(time.time() - t); good += got == want; n += 1
        print(model, "OK " if got == want else "BAD", got, "/", want, "|", text, round(took[-1], 1), flush=True)
    print("RESULT", model, good, "of", n, "seconds", round(sum(took) / n, 1), flush=True)
