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
FOLDERS = {"डाउनलोड": "Downloads", "डॉक्यूमेंट": "Documents", "डेस्कटॉप": "Desktop", "पिक्चर": "Pictures", "म्यूज़िक": "Music", "गाने": "Music"}
LOOK_IN = ["Desktop", "Documents", "Downloads"]                   # Jarvis looks for files only here
FILES = {".pdf", ".txt", ".docx", ".xlsx", ".pptx", ".csv", ".jpg", ".jpeg", ".png", ".mp4"}      # never a program
SONGS = {".mp3", ".ogg", ".wav", ".flac"}
MEANING = {"रसीद": "receipt", "बिजली": "electricity", "फोटो": "photo", "चिट्ठी": "letter"}      # words that sound different in English

NEVER = set("डिलीट दिलीट डिलिट मिटाओ मिटा मिटाना हटाओ हटा फॉर्मेट शटडाउन शटडॉउन रीस्टार्ट भेजो भेज खरीदो खरीद".split())
PAY, COMPUTER = ("पेमेंट", "पैसे"), ("लैपटॉप", "कंप्यूटर", "सिस्टम")
OPEN, PLAY = ("खोलो", "खोल", "खोलिए", "दिखाओ", "ओपन"), ("चलाओ", "चला", "बजाओ", "बजा", "लगाओ", "सुनाओ", "प्ले")
SONG = ("गाना", "गाने", "गीत", "भजन", "धुन", "संगीत", "म्यूज़िक")
SMALL = set("जार्विस मेरा मेरी मेरे मुझे हमें हमारा वाला वाली वाले फाइल फाइलें फोल्डर का की के को से में पर दो दे दीजिए करो कर जरा प्लीज वो वह यह एक और नाम है हैं कोई अब अभी तो जल्दी".split())
GOOD = 0.85                                                       # below this, Jarvis says that it found nothing


def plain(text):
    text = re.sub(r"[^\w\s\u0900-\u097F]|[।]", " ", text.replace("़", "").replace("ँ", "ं"))
    return [re.sub(r"(?<=..)्?वाल[ाेी]$", "", w) if len(w) > 5 else w for w in text.split()]      # 'बारिशवाला' → 'बारिश'


def heard(options, text, need=0.8, sound=False):
    """The first option that is in the sentence, even if one letter was heard wrongly or it was cut in two ('नोट पैड').
    sound=True also compares the sounds. Only for names of things: 'कार्ड' and the order 'खरीदो' sound almost the same."""
    said = plain(text)
    said += ["".join(two) for two in zip(said, said[1:])] if sound else []
    for o in options:
        word = plain(o)[0]
        if any(SequenceMatcher(None, word, w).ratio() >= need or (sound and len(skeleton(word)) > 2 and alike(word, w) >= max(need, .85)) for w in said):
            return o
    return None


def names(text):
    """'मेरा रिज़्यूमे खोलो' → ['रिज्यूमे']: the words that say which one."""
    drop = SMALL | {plain(w)[0] for w in (*OPEN, *PLAY, *SONG, "सुनो")}
    return [MEANING.get(w, w) for w in plain(text) if w not in drop and not (len(w) > 3 and heard(OPEN + PLAY, w))]


def place(name):
    """The real folder. On Windows, Desktop and Documents are often inside OneDrive, so we ask Windows."""
    if SYSTEM == 0 and HOME == Path.home():
        import winreg
        key = {"Desktop": "Desktop", "Documents": "Personal", "Downloads": "{374DE290-123F-4565-9164-39C4925E467B}", "Pictures": "My Pictures", "Music": "My Music"}[name]
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders") as k:
                return Path(os.path.expandvars(winreg.QueryValueEx(k, key)[0]))
        except OSError:
            pass
    return HOME / name


def all_files(folders, kinds):
    for name in folders:
        top = place(name)
        for f in top.rglob("*") if top.is_dir() else []:
            if f.suffix.lower() in kinds and not f.name.startswith((".", "~$")) and f.is_file() and f.resolve().is_relative_to(top.resolve()):
                yield f


def best(said, folders, kinds):
    """The file whose name sounds most like the words. If two are equally good, the newest."""
    good = [(round(s, 2), f.stat().st_mtime, f) for f in all_files(folders, kinds) if (s := score(said, f.stem)) >= GOOD] if said else []
    return max(good)[2] if good else None


def show(path):
    """Open it with the program that this computer uses for it."""
    print("Opening:", path)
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
        self.mixer.music.set_volume(0.35)                         # quiet, but headphones are better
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
    folder = place(FOLDERS[heard(FOLDERS, text, .7, sound=True)])
    if not folder.is_dir():
        return "यह फ़ोल्डर नहीं मिला।"
    show(folder)
    return "फ़ोल्डर खोल रहा हूँ।"


def open_file(text):
    said = names(text)
    f = best(said, LOOK_IN, FILES)
    if not f:
        return "इस नाम की फ़ाइल नहीं मिली।" if said else "कौन-सी फ़ाइल खोलूँ?"
    show(f)
    return "मिल गई। फ़ाइल खोल रहा हूँ।"


def play_song(text):
    said = names(text)
    f = best(said, ["Music"], SONGS) if said else random.choice(list(all_files(["Music"], SONGS)) or [None])
    if not f:
        return "यह गाना आपके म्यूज़िक फ़ोल्डर में नहीं मिला।"
    player.play(f)
    return "गाना चला रहा हूँ।"


def stop_song(text):
    return "गाना बंद कर दिया।" if player.stop() else "अभी कोई गाना नहीं चल रहा।"


def refuse(text):
    return "यह काम मैं आवाज़ से नहीं करता। इसे आप ख़ुद कीजिए।"


def leave(text):
    return "ठीक है, रहने देता हूँ।"


def find(text):
    """Which hand is needed? None: this is not a job for the hands."""
    words = set(plain(text))
    opening, order = heard(OPEN, text, .85), heard(OPEN + PLAY, text, .85)
    folder, song, off = heard(("फोल्डर",), text), heard(SONG, text), words & {"बंद", "रोको", "रोक", "स्टॉप"}
    app = heard(APPS, text, sound=True) if opening else None
    if heard(("नोट",), text, .9) and not app:                     # 'नोट करो कि पेमेंट करनी है' is a note, not an order
        return None
    asking = words & {"कैसे", "क्यों", "कब", "किसने", "कौन"}
    if not asking and (words & NEVER or (off and heard(COMPUTER, text)) or (not order and heard(PAY, text) and words & {"करो", "कर", "दो"})):
        return refuse
    if order and words & {"मत", "नहीं", "ना"}:
        return leave
    if app:
        return open_app
    if opening and folder and heard(FOLDERS, text, .7, sound=True):
        return open_folder
    if song and off:
        return stop_song
    if song and order:
        return play_song
    if not opening:
        return None
    if heard(("फाइल",), text) or best(names(text), LOOK_IN, FILES):
        return open_file
    return open_folder if heard(FOLDERS, text, sound=True) else None


def do(text):
    """Do the job and give back what Jarvis says. A problem is said, too: Jarvis must not fall silent."""
    try:
        job = find(text)
        return job(text) if job else None
    except Exception as problem:
        print("Problem:", type(problem).__name__, problem)
        return "यह नहीं खुला। वजह स्क्रीन पर लिखी है।"


if __name__ == "__main__":
    while (line := input("You: ").strip()):
        print("Jarvis:", do(line) or "(not a job for the hands)")
