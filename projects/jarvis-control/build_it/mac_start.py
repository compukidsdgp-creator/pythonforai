"""Only for Mac and Linux. Write  import mac_start  as the first line of my_hands.py, then os.startfile(...) works here, too."""
import os
import subprocess
import sys

MAC = {"notepad.exe": "TextEdit", "calc.exe": "Calculator", "mspaint.exe": "Preview"}
LINUX = {"notepad.exe": "gnome-text-editor", "calc.exe": "gnome-calculator", "mspaint.exe": "drawing"}


def startfile(what):
    what = str(what)
    if sys.platform == "darwin":
        subprocess.Popen(["open", "-a", MAC[what]] if what in MAC else ["open", what])
    else:
        subprocess.Popen([LINUX[what]] if what in LINUX else ["xdg-open", what])


if not hasattr(os, "startfile"):
    os.startfile = startfile
