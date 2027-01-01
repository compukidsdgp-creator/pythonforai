"""A short test, no video: does Enter work in the App Pad with the keyboard of a real Android system?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent) if "__file__" in globals() else "studio/record")
import film_phone_python as f  # noqa: E402

f.STEP["6"] = "import streamlit as st\nst.title('x')"
f.before()
f.js("""window.L=[];['beforeinput','input','keydown'].forEach(t=>document.getElementById('src').addEventListener(t,e=>L.push([t,e.inputType||e.key,e.data||'',document.getElementById('src').selectionStart,document.getElementById('src').value.length].join(' ')),true));1""")
WANT = "if x:\n    y\n    if z:\n        w\n\nv"
bad = 0
for n in range(3):
    f.press("Code", pause=1.2); f.js("localStorage.clear();var s=document.getElementById('src');s.value='';s.dispatchEvent(new Event('input'));L.length=0;1"); f.tap(640, 640, 1.5)
    for part in ("if x:", "\n", "y", "\n", "if z:", "\n", "w", "\n", "\n", "v"):
        f.typ(part, .03 if n else .2)
    got = f.text(); bad += got != WANT; print("TEST", n, repr(got), got == WANT, flush=True)
    # in the middle of a text that is already there
    f.js("var s=document.getElementById('src');s.value='a\\nif b:\\nc';s.dispatchEvent(new Event('input'));1"); f.CUR[0] = 3; f.line(2); f.typ("\n", .03); f.typ("d", .03)
    got = f.text(); bad += got != "a\nif b:\n    d\nc"; print("MIDDLE", repr(got), flush=True)
print("EVENTS", *f.js("L.slice(0,40).join('\\n')").split("\n"), sep="\n  ")
raise SystemExit(bad)
