"""Hands for Jarvis: it opens apps, folders and files, and plays songs. It never deletes, sends or switches off anything.

    python hands.py                  type a command, no microphone needed"""
import os
import random
import re
import subprocess
import sys
from difflib import SequenceMatcher
from pathlib import Path

from sounds import alike, score, skeleton

HOME = Path.home()
SYSTEM = {"win32": 0, "darwin": 1}.get(sys.platform, 2)          # Windows, Mac, Linux

# Only what is written here can be started. Add your own apps. The words are what Jarvis may hear.
APPS = {
    "कैलकुलेटर": (["calc.exe"], ["open", "-a", "Calculator"], ["gnome-calculator"]),
    "नोटपैड": (["notepad.exe"], ["open", "-a", "TextEdit"], ["gnome-text-editor"]),
    "पेंट": (["mspaint.exe"], ["open", "-a", "Preview"], ["drawing"]),
    "ब्राउज़र": (["cmd", "/c", "start", "", "https://www.google.com"], ["open", "https://www.google.com"], ["xdg-open", "https://www.google.com"]),
}
FOLDERS = {"डाउनलोड": "Downloads", "डॉक्यूमेंट": "Documents", "डेस्कटॉप": "Desktop", "पिक्चर": "Pictures", "म्यूज़िक": "Music"}
LOOK_IN = ["Desktop", "Documents", "Downloads"]                   # Jarvis looks for files only here
MUSIC = "Music"
FILES = {".pdf", ".txt", ".docx", ".xlsx", ".pptx", ".csv", ".jpg", ".jpeg", ".png", ".mp4"}      # never a program
SONGS = {".mp3", ".ogg", ".wav", ".flac"}
MEANING = {"रसीद": "receipt", "बिजली": "electricity", "फोटो": "photo", "चिट्ठी": "letter"}      # words that sound different in English

NEVER = ("डिलीट", "दिलीट", "मिटाओ", "मिटा", "हटाओ", "हटा", "फॉर्मेट", "शटडाउन", "भेजो", "भेज", "खरीदो", "पेमेंट")
OPEN, PLAY = ("खोलो", "खोल", "खोलिए", "दिखाओ", "ओपन"), ("चलाओ", "चला", "बजाओ", "बजा", "लगाओ", "सुनाओ")
SONG = ("गाना", "गाने", "गीत", "भजन", "धुन", "संगीत")
SMALL = set("जार्विस मेरा मेरी मेरे वाला वाली वाले फाइल फ़ाइल फोल्डर का की के को से में पर दो दीजिए करो कर जरा प्लीज वो वह एक और नाम है हैं कोई अब तो".split())
CHOICE = 0.72                                                     # below this, Jarvis says that it found nothing


def plain(text):
    return re.sub(r"[^\w\s\u0900-\u097F]|[।]", " ", text.replace("़", "").replace("ँ", "ं")).split()


def heard(options, text, need=0.8, sound=False):
    """The first option that is in the sentence, even if one letter was heard wrongly.
    sound=True also compares the sounds. Only for names of things: 'कार्ड' and the order 'खरीदो' sound almost the same."""
    said = plain(text)
    for o in options:
        word = plain(o)[0]
        if any(SequenceMatcher(None, word, w).ratio() >= need or (sound and len(skeleton(word)) > 2 and alike(word, w) >= max(need, .85)) for w in said):
            return o
    return None


def names(text):
    """'मेरा रिज़्यूमे खोलो' → ['रिज्यूमे']: the words that say which one."""
    drop = SMALL | {plain(w)[0] for w in (*OPEN, *PLAY, *SONG, "गानो", "सुनो")}
    out = []
    for w in plain(text):
        if w not in drop and not (len(w) > 3 and heard(OPEN + PLAY, w)):
            out.append(MEANING.get(w, w))
    return out


def best(said, places, kinds):
    """The file whose name sounds most like the words. If two are equally good, the newest."""
    found = []
    for place in places:
        for f in sorted((HOME / place).rglob("*")) if (HOME / place).is_dir() else []:
            if f.suffix.lower() in kinds and not f.name.startswith((".", "~$")):
                s = score(said, f.stem)
                if s >= CHOICE:
                    found.append((round(s, 2), f.stat().st_mtime, f))
    return max(found)[2] if found else None


def show(path):
    """Open it with the program that this computer uses for it."""
    if SYSTEM == 0:
        os.startfile(path)
    else:
        subprocess.Popen(["open" if SYSTEM == 1 else "xdg-open", str(path)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def start(app):
    """A fixed command from our own list. Nothing that was spoken is ever run."""
    subprocess.Popen(APPS[app][SYSTEM], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


class Player:
    """Songs from your own Music folder."""
    def __init__(self):
        self.mixer, self.on = None, False

    def play(self, path):
        if self.mixer is None:
            os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")
            from pygame import mixer
            mixer.init()
            self.mixer = mixer
        self.mixer.music.load(str(path))
        self.mixer.music.set_volume(0.35)                         # quiet, so that Jarvis can still hear you
        self.mixer.music.play()
        self.on = True

    def stop(self):
        if self.on:
            self.mixer.music.stop()
        was, self.on = self.on, False
        return was


player = Player()


def open_app(text):
    app = heard(APPS, text, sound=True)
    try:
        start(app)
    except OSError:
        return f"{app} इस कंप्यूटर पर नहीं मिला।"
    return f"{app} खोल रहा हूँ।"


def open_folder(text):
    name = heard(FOLDERS, text, .7, sound=True)
    if not (HOME / FOLDERS[name]).is_dir():
        return "यह फ़ोल्डर नहीं मिला।"
    show(HOME / FOLDERS[name])
    return f"{name} फ़ोल्डर खोल रहा हूँ।"


def open_file(text):
    said = names(text)
    f = best(said, LOOK_IN, FILES)
    if not f:
        return f"{' '.join(said)} नाम की फ़ाइल नहीं मिली।" if said else "कौन-सी फ़ाइल खोलूँ?"
    show(f)
    return "मिल गई। फ़ाइल खोल रहा हूँ।"


def play_song(text):
    said = names(text)
    if said:
        f = best(said, [MUSIC], SONGS)
    else:
        songs = [x for x in (HOME / MUSIC).rglob("*") if x.suffix.lower() in SONGS] if (HOME / MUSIC).is_dir() else []
        f = random.choice(songs) if songs else None
    if not f:
        return "यह गाना आपके म्यूज़िक फ़ोल्डर में नहीं मिला।"
    player.play(f)
    return "गाना चला रहा हूँ।"


def stop_song(text):
    return "गाना बंद कर दिया।" if player.stop() else "अभी कोई गाना नहीं चल रहा।"


def refuse(text):
    return "यह काम मैं आवाज़ से नहीं करता। इसे आप ख़ुद कीजिए।"


def find(text):
    """Which hand is needed? None: this is not a job for the hands."""
    if heard(("नोट",), text, .9):                                 # 'नोट करो कि पेमेंट करनी है' is a note, not an order
        return None
    song = heard(SONG, text)
    order = heard(OPEN, text, .85) or heard(PLAY, text, .85)
    if heard(NEVER, text, .85) and not re.search("कैसे|क्यों|क्या|कब", text):
        return refuse
    if song and heard(("बंद", "रोको", "रोक", "स्टॉप"), text):
        return stop_song
    if song and order:
        return play_song
    if not heard(OPEN, text, .85):
        return None
    if heard(APPS, text, sound=True):
        return open_app
    if heard(("फोल्डर",), text) and heard(FOLDERS, text, .7, sound=True):
        return open_folder
    if heard(("फाइल",), text) or best(names(text), LOOK_IN, FILES):
        return open_file
    return None


def do(text):
    job = find(text)
    return job(text) if job else None


if __name__ == "__main__":
    while (line := input("You: ").strip()):
        print("Jarvis:", do(line) or "(not a job for the hands)")
