import os

APPS = {"नोटपैड": "notepad.exe", "कैलकुलेटर": "calc.exe", "पेंट": "mspaint.exe"}


def do(text):
    for name in APPS:
        if name in text:
            os.startfile(APPS[name])
            return name + " खोल रहा हूँ।"


print(do("पेंट खोलो"))
