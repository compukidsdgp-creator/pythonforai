"""A real run on a Windows computer: every command opens the real thing, then we ask Windows which windows are open."""
import base64
import ctypes
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
sys.stdout.reconfigure(encoding="utf-8")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")                 # GitHub's computer has no speaker
import hands
import sample_files

print("Folders:", *(hands.place(n) for n in hands.FOLDERS.values()))
print("Samples:", sample_files.make())


def windows():
    out, u = [], ctypes.windll.user32
    kind = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)

    def one(h, _):
        if u.IsWindowVisible(ctypes.c_void_p(h)):
            b = ctypes.create_unicode_buffer(200)
            u.GetWindowTextW(ctypes.c_void_p(h), b, 200)
            if b.value:
                out.append(b.value)
        return True
    u.EnumWindows(kind(one), 0)
    return out


def picture(name):
    from PIL import ImageGrab
    im = ImageGrab.grab().convert("RGB")
    im.thumbnail((1100, 900))
    im.save(name + ".jpg", quality=70)
    data = base64.b64encode(Path(name + ".jpg").read_bytes()).decode()
    for i in range(0, len(data), 3000):                           # long lines break GitHub's log
        print("PIC", name, i // 3000, data[i:i + 3000])


log = []
for said in ("कैलकुलेटर खोलो", "नोटपैड खोलो", "पेंट खोलो", "शॉपिंग लिस्ट खोलो", "टाइम टेबल दिखाओ", "मेरा रिज़्यूमे खोलो", "एडमिट कार्ड खोलो", "डाउनलोड फ़ोल्डर खोलो", "बारिश वाला गाना चलाओ", "गाना बंद करो", "पुरानी फ़ाइलें डिलीट करो", "ब्राउज़र खोलो"):
    before = windows()
    t = time.time()
    try:
        answer = hands.do(said)
    except Exception as e:
        answer = f"ERROR {type(e).__name__}: {e}"
    ms = round((time.time() - t) * 1000)
    playing = bool(hands.player.mixer and hands.player.mixer.music.get_busy())
    time.sleep(6)
    log.append(dict(said=said, answer=answer, ms=ms, new=[w for w in windows() if w not in before], playing=playing))
    print(json.dumps(log[-1], ensure_ascii=False), flush=True)
    if said.split()[0] in ("पेंट", "मेरा", "डाउनलोड", "ब्राउज़र"):
        picture("win" + str(len(log)))
