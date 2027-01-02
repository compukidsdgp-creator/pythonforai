import os
import my_files
import sounds

APPS = {"नोटपैड": "notepad.exe", "कैलकुलेटर": "calc.exe", "पेंट": "mspaint.exe"}
OPEN = ["खोलो", "खुलो", "दिखाओ", "चलाओ"]
NO = ["मत", "नहीं"]


def do(text):
    if not any(word in text for word in OPEN):
        return None
    if any(word in text.split() for word in NO):
        return "ठीक है, नहीं खोलता।"
    for name in APPS:
        if sounds.same(text, name):
            os.startfile(APPS[name])
            return name + " खोल रहा हूँ।"
    for file in my_files.all_files():
        if sounds.same(text, file.stem):
            os.startfile(file)
            return "मिल गया, खोल रहा हूँ।"
    return "इस नाम की कोई चीज़ नहीं मिली।"
