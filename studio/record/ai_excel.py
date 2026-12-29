"""Records the real expense desk for the video: the real tool with the real AI, and the real files opened in LibreOffice Calc. Runs on GitHub (record.yml).
Everything on these pictures was done by the programs. All names and amounts are invented."""
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

from openpyxl import Workbook, load_workbook
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
PRO, OUT, TMP = ROOT / "projects/expense-desk", ROOT / "studio/screens/pfa_ai_excel", Path("/tmp/rec_xl")
if not shutil.which("xdotool") or not shutil.which("soffice"):
    subprocess.run("sudo apt-get update -q >/dev/null; sudo apt-get install -y -q libreoffice-calc libreoffice-gtk3 xdotool openbox xvfb imagemagick fonts-crosextra-carlito fonts-crosextra-caladea >/dev/null", shell=True, check=True)
shutil.rmtree(TMP, ignore_errors=True)
shutil.rmtree(OUT, ignore_errors=True)
OUT.mkdir(parents=True)
for d in ("a", "own"):
    (TMP / d).mkdir(parents=True)
    for f in ("desk.py", "make_claims.py"):
        shutil.copy(PRO / f, TMP / d)
LOG = {"when": time.strftime("%Y-%m-%d"), "shots": []}
sys.path[:0] = [str(PRO), str(PRO / "tests")]
import desk  # noqa: E402
import make_claims  # noqa: E402
from asks import MINI  # noqa: E402


def py(d, *a):
    r = subprocess.run([sys.executable, *a], cwd=TMP / d, capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    print(a, r.returncode, r.stdout[-1500:], r.stderr[-800:])
    assert r.returncode == 0
    return r.stdout.strip().split("\n")


# ---- the real tool with the real AI
py("a", "make_claims.py")
t = time.time()
LOG["run"] = py("a", "desk.py", "claims.xlsx")
LOG["run_s"] = round(time.time() - t)
heads = [r[4] for r in load_workbook(TMP / "a/claims-sorted.xlsx")["Clean"].iter_rows(min_row=2, values_only=True)]
notes = [c[2] for c in make_claims.claims()]
rec = json.loads((PRO / "tests/real_run.json").read_text(encoding="utf-8"))
LOG["heads"], LOG["same_as_test"] = heads, sum(a == b for a, b in zip(heads, rec["heads"]))

# ---- the prompt to copy, ten notes, in a plain chat
ten = [notes[i] for i in (0, 1, 2, 3, 5, 10, 12, 30, 35, 41)]
prompt = (PRO / "prompt.md").read_text(encoding="utf-8") + "\n".join(f"{i}. {n}" for i, n in enumerate(ten, 1))
LOG["prompt_notes"], LOG["prompt_answer"] = ten, desk.ask([{"role": "user", "content": prompt}])
print(LOG["prompt_answer"])

# ---- the same tool for a small shop: other heads
s = (TMP / "own/desk.py").read_text(encoding="utf-8")
own = '''HEADS = {"Stock": "goods bought to sell: cloth, boxes from the wholesaler", "Rent and light": "shop rent, electricity, water bill",
         "Staff": "salary, advance, tea and lunch for the staff", "Transport": "auto, tempo, delivery"}'''
s, n = re.subn(r'HEADS = \{.*?\}', lambda m: own, s, count=1, flags=re.S)
assert n == 1
(TMP / "own/desk.py").write_text(s, encoding="utf-8")
wb = Workbook()
ws = wb.active
ws.title = "Shop"
SHOP = [("01/12/2026", "Shop", "dukaan ka kiraya December", "Rs. 12,000/-"), ("02/12/2026", "Raju", "20 kurta wholesaler se", "₹9,400"), ("03-12-26", "Raju", "tempo godown se dukaan", "650/-"), ("05/12/2026", "Shop", "bijli ka bill", "Rs 2,140"),
        ("06/12/2026", "Mina", "staff ki chai", "180"), ("08.12.2026", "Raju", "saree 12 piece naya maal", "₹15,600"), ("10/12/2026", "Mina", "Suresh ko advance", "Rs. 2,000/-"), ("11/12/2026", "Raju", "auto customer delivery", "about 120")]
for r in (("Date", "Name", "Note", "Amount"), *SHOP):
    ws.append(r)
for c, w in zip("ABCD", (13, 10, 34, 16)):
    ws.column_dimensions[c].width = w
wb.save(TMP / "own/shop.xlsx")
LOG["own_run"] = py("own", "desk.py", "shop.xlsx")
LOG["own"] = [[str(x) for x in r[:5]] for r in load_workbook(TMP / "own/shop-sorted.xlsx")["Clean"].iter_rows(min_row=2, values_only=True)]
LOG["own_heads"] = own.split("\n")

# ---- the 6-row test sheet
wb = Workbook()
ws = wb.active
ws.title = "Clean"
ws.append(["Date", "Name", "Note", "Amount", "Head"])
for r in MINI:
    ws.append(list(r))
for r in ws.iter_rows(min_row=2, max_col=1):
    r[0].number_format = "dd/mm/yyyy"
for c, w in zip("ABCDEFG", (13, 10, 14, 11, 12, 3, 44)):
    ws.column_dimensions[c].width = w
wb.save(TMP / "a/six.xlsx")

# ---- a real screen with a real Calc
prof = TMP / "prof/user"
prof.mkdir(parents=True)
(prof / "registrymodifications.xcu").write_text('''<?xml version="1.0" encoding="UTF-8"?>
<oor:items xmlns:oor="http://openoffice.org/2001/registry" xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
<item oor:path="/org.openoffice.Office.Linguistic/SpellChecking"><prop oor:name="IsSpellAuto" oor:op="fuse"><value>false</value></prop></item>
<item oor:path="/org.openoffice.Office.Common/Misc"><prop oor:name="ShowTipOfTheDay" oor:op="fuse"><value>false</value></prop></item>
<item oor:path="/org.openoffice.Office.Calc/Input"><prop oor:name="AutoInput" oor:op="fuse"><value>false</value></prop></item>
<item oor:path="/org.openoffice.Setup/Office"><prop oor:name="LastTimeDonateShown" oor:op="fuse"><value>4000000000</value></prop><prop oor:name="LastTimeGetInvolvedShown" oor:op="fuse"><value>4000000000</value></prop></item>
</oor:items>''', encoding="utf-8")
os.environ.update(DISPLAY=":77", SAL_FORCEDPI="192", SAL_USE_VCLPLUGIN="gen")
quiet = dict(stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
X = subprocess.Popen(["Xvfb", ":77", "-screen", "0", "2560x1440x24"], **quiet)
time.sleep(2)
WM = subprocess.Popen(["openbox"], **quiet)
xd = lambda *a: subprocess.run(["xdotool", *map(str, a)], capture_output=True, text=True).stdout.strip()


def shot(name, wait=1.0):
    time.sleep(wait)
    subprocess.run(["import", "-window", "root", str(TMP / "s.png")], check=True)
    Image.open(TMP / "s.png").convert("RGB").save(OUT / f"{name}.jpg", quality=88)
    LOG["shots"].append(name)
    print("shot", name, flush=True)


def show(path):
    p = subprocess.Popen(["soffice", f"-env:UserInstallation=file://{TMP}/prof", "--norestore", "--nologo", "--calc", str(path)], **quiet)
    w = ""
    for _ in range(60):
        time.sleep(1)
        w = xd("search", "--name", Path(path).name).split("\n")[-1]
        if w:
            break
    assert w, "no window"
    time.sleep(4)
    xd("windowactivate", w), xd("key", "Escape")
    for a in (("windowsize", w, 2560, 1440), ("windowmove", w, 0, 0)):
        xd(*a)
    xd("set_window", "--overrideredirect", 1, w)
    xd("mousemove", 2500, 1300)
    time.sleep(2)
    return p


def close():
    subprocess.run(["pkill", "-f", "soffice.bin"])
    time.sleep(3)


def go(cell):
    xd("key", "ctrl+shift+t"), time.sleep(.4)
    xd("key", "ctrl+a"), xd("type", "--delay", 30, cell), xd("key", "Return"), time.sleep(.6)


show(TMP / "a/claims.xlsx")
shot("claims")
go("C40"), go("D70"), shot("claims_down")
close()
show(TMP / "a/claims-sorted.xlsx")
shot("clean")
bad = notes.index("metro card recharge") + 2
LOG["metro"] = [bad, heads[bad - 2]]
go(f"E{bad + 8}"), go(f"E{bad}"), shot("metro")
xd("key", "ctrl+Next"), shot("summary_before")
xd("key", "ctrl+Prior"), go(f"E{bad}")
xd("type", "--delay", 60, "Travel"), xd("key", "Return"), time.sleep(.5), go(f"E{bad}"), shot("metro_fixed")
xd("key", "ctrl+Next"), shot("summary")
go("B2"), shot("summary_formula")
close()
show(TMP / "a/six.xlsx")
shot("six")
for name, f in (("six_wrong", "=COUNTA(B2:B81)-1"),):
    go("G2")
    xd("type", "--delay", 40, f), shot(name + "_typed"), xd("key", "Return"), time.sleep(.5), go("G2"), shot(name)
go("G4")
f = '=SUMIFS(D2:D7,B2:B7,"Kabir",E2:E7,"Food")'
xd("type", "--delay", 40, f), shot("six_sumifs_typed"), xd("key", "Return"), time.sleep(.5), go("G4"), shot("six_sumifs")
close()
show(TMP / "own/shop-sorted.xlsx")
shot("own")
xd("key", "ctrl+Next"), shot("own_summary")
close()
WM.terminate(), X.terminate()
(OUT / "log.json").write_text(json.dumps(LOG, ensure_ascii=False, indent=1), encoding="utf-8")
