"""Two computer voices say the commands, Whisper writes them down, the hands choose. Nothing is opened."""
import json
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path[:0] = [str(HERE.parent), str(HERE.parents[1] / "jarvis-hindi")]
import ears
import hands
import jarvis
import jarvis_with_hands  # noqa: F401  (adds the new words)
import mouth
import sample_files

hands.HOME = Path(tempfile.mkdtemp())
sample_files.make(hands.HOME)
did = []
hands.show = lambda p: did.append(Path(p).name)
hands.start = did.append
hands.player.play = lambda p: did.append(Path(p).name)
hands.player.stop = lambda: did.append("stop") or True
WANT = {"कैलकुलेटर खोलो": "कैलकुलेटर", "नोटपैड खोलो": "नोटपैड", "ब्राउज़र खोलो": "ब्राउज़र", "मेरा रिज़्यूमे खोलो": "resume.pdf", "बिजली का बिल खोलो": "electricity-bill-january.pdf", "सेल्स रिपोर्ट खोलो": "Sales_Report_2026.csv",
        "टाइम टेबल दिखाओ": "timetable.png", "एडमिट कार्ड खोलो": "admit-card.pdf", "शॉपिंग लिस्ट खोलो": "shopping list.txt", "डाउनलोड फ़ोल्डर खोलो": "Downloads", "बारिश वाला गाना चलाओ": "barish.wav", "गाना बंद करो": "stop", "पुरानी फ़ाइलें डिलीट करो": "refused"}
out = []
for voice in ("hf_alpha", "hm_psi"):
    mouth.VOICE = voice
    for said, want in WANT.items():
        sound, rate = mouth.make("जार्विस, " + said + "।")
        n = int(len(sound) * 16000 / rate)
        heard = ears.to_text(np.interp(np.linspace(0, len(sound), n), np.arange(len(sound)), sound).astype(np.float32))
        q = jarvis.called(heard)
        did.clear()
        a = hands.do(q) if q else None
        got = did[0] if did else "refused" if a == hands.refuse("") else a
        out.append(dict(voice=voice, said=said, heard=heard, did=got, ok=got == want))
        print(json.dumps(out[-1], ensure_ascii=False), flush=True)
print(sum(x["ok"] for x in out), "of", len(out))
print("LOG", json.dumps(out, ensure_ascii=False))
