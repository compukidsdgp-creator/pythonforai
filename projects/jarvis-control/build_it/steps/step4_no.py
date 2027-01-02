import os

APPS = {"नोटपैड": "notepad.exe", "कैलकुलेटर": "calc.exe", "पेंट": "mspaint.exe"}
OPEN = ["खोलो", "खुलो", "दिखाओ", "चलाओ"]
NO = ["मत", "नहीं"]


def do(text):
    if not any(word in text for word in OPEN):
        return None
    if any(word in text.split() for word in NO):
        return "ठीक है, नहीं खोलता।"
    for name in APPS:
        if name in text:
            os.startfile(APPS[name])
            return name + " खोल रहा हूँ।"
