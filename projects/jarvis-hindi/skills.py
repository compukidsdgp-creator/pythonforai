"""Skills: small jobs that Python does itself, so the answer is always exact."""
import re
import webbrowser
from datetime import datetime
from difflib import SequenceMatcher
from pathlib import Path

import requests

NOTES = Path("notes.txt")
DAYS = ["सोमवार", "मंगलवार", "बुधवार", "गुरुवार", "शुक्रवार", "शनिवार", "रविवार"]
MONTHS = ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"]
SITES = {"यूट्यूब": "https://www.youtube.com", "गूगल": "https://www.google.com", "गिटहब": "https://github.com"}
CITY = ("दुर्गापुर", "Durgapur")          # what Jarvis says, and what the map search needs


def part_of_day(hour):
    return "सुबह" if 4 <= hour < 12 else "दोपहर" if hour < 16 and hour >= 12 else "शाम" if 16 <= hour < 20 else "रात"


def tell_time(text, now=None):
    now = now or datetime.now()
    minutes = f"बजकर {now.minute} मिनट" if now.minute else "बजे"
    return f"अभी {part_of_day(now.hour)} के {now.hour % 12 or 12} {minutes} हुए हैं।" if now.minute else f"अभी {part_of_day(now.hour)} के {now.hour % 12 or 12} बजे हैं।"


def tell_date(text, now=None):
    now = now or datetime.now()
    return f"आज {DAYS[now.weekday()]} है, {now.day} {MONTHS[now.month - 1]}।"


def weather(text):
    try:
        place = requests.get("https://geocoding-api.open-meteo.com/v1/search", params={"name": CITY[1], "count": 1}, timeout=10).json()["results"][0]
        now = requests.get("https://api.open-meteo.com/v1/forecast", params={"latitude": place["latitude"], "longitude": place["longitude"], "current": "temperature_2m,relative_humidity_2m"}, timeout=10).json()["current"]
    except (requests.RequestException, KeyError, IndexError, ValueError):
        return "मौसम की जानकारी अभी नहीं मिली। इंटरनेट देख लीजिए।"
    return f"{CITY[0]} में अभी {round(now['temperature_2m'])} डिग्री तापमान है, और नमी {now['relative_humidity_2m']} प्रतिशत।"


def open_site(text):
    for name, url in SITES.items():
        if has(name, text):
            webbrowser.open(url)
            return f"{name} खोल रहा हूँ।"
    return None                                     # not a site we know: let the brain answer


def save_note(text):
    note = re.sub(r"^.*?(नोट\s+कर\s+(?:लो|दो|लेना|देना)|नोट\s+क\S+|याद\s+रख\s+लो|याद\s+रख\S*|लिख\s+लो)", "", text)          # keep only what comes after the order
    note = re.sub(r"^\s*(कि|की)\s+", "", note).strip(" ,।")
    if not note:
        return "क्या लिखना है?"
    with NOTES.open("a", encoding="utf-8") as f:
        f.write(f"{datetime.now():%d-%m-%Y %H:%M}  {note}\n")
    return "लिख लिया।"


def read_notes(text):
    lines = NOTES.read_text(encoding="utf-8").splitlines() if NOTES.exists() else []
    if not lines:
        return "अभी कोई नोट नहीं है।"
    return "आपके नोट: " + ", ".join(line.split("  ", 1)[1] for line in lines[-3:]) + "।"


# The first skill whose words are all in the sentence gets the job.
SKILLS = [
    (("नोट", "करो"), save_note), (("नोट", "कर", "लो"), save_note), (("नोट", "सुनाओ"), read_notes), (("याद", "रखो"), save_note), (("लिख", "लो"), save_note),
    (("समय", "हुआ"), tell_time), (("समय", "बताओ"), tell_time), (("टाइम", "बताओ"), tell_time), (("टाइम", "हुआ"), tell_time),
    (("कितने", "बजे"), tell_time), (("अभी", "समय"), tell_time), (("अभी", "टाइम"), tell_time), (("समय", "क्या", "है"), tell_time), (("तारीख",), tell_date),
    (("मौसम",), weather), (("तापमान",), weather), (("खोलो",), open_site),
]


def plain(text):
    return re.sub(r"[^\w\s\u0900-\u097F]|[।़ँ]", " ", text.replace("़", "").replace("ँ", "ं")).split()


def has(word, text):
    """Is the word there, even if one letter was heard wrongly? 'ताइम' counts as 'टाइम'."""
    word = plain(word)[0]
    return any(SequenceMatcher(None, word, w).ratio() >= 0.74 for w in plain(text))


def find(text):
    for words, job in SKILLS:
        if all(has(w, text) for w in words):
            return job
    return None
