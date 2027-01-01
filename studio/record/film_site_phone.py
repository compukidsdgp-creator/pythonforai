"""The website of 'Free website in one evening' on a real Android system: serve.py phone runs on the computer, Chrome on the phone opens it. Only pictures, no film (film-android.yml with keep=no)."""
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent) if "__file__" in globals() else "studio/record")
import film_phone_app as fa  # noqa: E402
from film_phone_app import press  # noqa: E402
from phone import adb, names, pic, sh  # noqa: E402

KIT = fa.ROOT / "projects/evening-website/build_it"
(KIT / "my_site/index.html").write_text((KIT / "steps/step6_repaired.html").read_text(encoding="utf-8"), encoding="utf-8")
server = subprocess.Popen([sys.executable, "-u", "serve.py", "phone"], cwd=KIT)
time.sleep(40)
sh("am start -a android.intent.action.VIEW -d 'about:blank' com.android.chrome")
time.sleep(8)
for w in ("Use without an account", "No thanks", "Got it", "No, thanks"):
    press(w, 4, must=False)
sh("am start -a android.intent.action.VIEW -d 'http://10.0.2.2:8000' com.android.chrome")
time.sleep(10)
press("No thanks", 3, must=False)
pic("site")
L = names()
bar = [x for x in L if x[1] == "SeekBar"]
if not bar:
    raise SystemExit("no dial on the phone")
a, t, b, d = bar[0][2]
y, left, right = (t + d) // 2, a + (b - a) * .065, a + (b - a) * .935
for i in range(1, 9):
    x0, x1 = (left + (right - left) * k / 8 for k in (i - 1, i))
    sh(f"input swipe {int(x0)} {y} {int(x1)} {y} 500")
    time.sleep(.6)
    pic(f"turn{i}")
press("Me", pause=1.5)
sh("input swipe 540 1900 540 700 600")
time.sleep(1.5)
pic("picture")
server.terminate()
