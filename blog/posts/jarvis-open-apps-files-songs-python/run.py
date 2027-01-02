# Match the sound, not the letters. Only Python, nothing to install.
HINDI = {"क": "k", "ख": "k", "र": "r", "ज": "s", "स": "s", "म": "m", "ब": "b", "ल": "l",
         "ट": "t", "त": "t", "ड": "d", "द": "d", "प": "p", "फ": "f"}
ENGLISH = {"c": "k", "k": "k", "r": "r", "s": "s", "z": "s", "m": "m", "b": "b", "l": "l",
           "t": "t", "d": "d", "p": "p", "f": "f"}

def skeleton(word):
    word = word.lower().replace("ph", "f")
    return "".join(HINDI.get(ch, "") + ENGLISH.get(ch, "") for ch in word)

pairs = [("रिज्यूमे", "resume"), ("बिल", "bill"), ("टाइमटेबल", "timetable"), ("फोटो", "photo")]
for hindi, english in pairs:
    a, b = skeleton(hindi), skeleton(english).replace("ll", "l")
    print(hindi, "=", a, "|", english, "=", b, "|", "same" if a == b else "different")

print("Careful:     कार्ड =", skeleton("कार्ड"), "and खरीदो =", skeleton("खरीदो"))
