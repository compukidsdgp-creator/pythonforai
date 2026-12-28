from datetime import datetime
from difflib import SequenceMatcher

# What Whisper wrote. Change a sentence, then run it again.
heard = "जार्विस ताइम बताओ"

def same(a, b):
    """One wrong letter is fine: ताइम counts as टाइम."""
    return SequenceMatcher(None, a, b).ratio() >= 0.74

def tell_time():
    now = datetime.now()
    return f"अभी {now.hour} बजकर {now.minute} मिनट हुए हैं।"

skills = {"टाइम": tell_time, "नोट": lambda: "लिख लिया।"}

name, *words = heard.split()
if not same(name, "जार्विस"):
    print("(quiet: nobody called my name)")
else:
    for key, job in skills.items():
        if any(same(key, w) for w in words):
            print("Jarvis:", job())
            break
    else:
        print("No skill fits, so this goes to the AI model.")
