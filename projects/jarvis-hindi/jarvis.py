"""My Jarvis: a Hindi voice assistant that lives on your laptop.

    python jarvis.py                 talk to it (microphone and window)
    python jarvis.py --type          type instead of talking, no microphone needed
"""
import argparse
import threading
import time
from difflib import SequenceMatcher

import brain
import skills

NAME = "जार्विस"


def called(text):
    """'जारविस, समय बताओ' → 'समय बताओ'. None if the first words are not the name."""
    words = text.replace(",", " ").replace("।", " ").split()
    for i in range(min(3, len(words))):             # 'सुनो जार्विस …' also works
        for n in (1, 2):                            # Whisper sometimes writes 'जार विस'
            word = "".join(words[i:i + n])
            if word[0] == NAME[0] and SequenceMatcher(None, word, NAME).ratio() >= 0.7:     # same first letter, so not 'सर्विस'
                return " ".join(words[i + n:])
    return None


def answer(question):
    job = skills.find(question)
    reply = job(question) if job else None
    return reply or brain.think(question)


def listen_forever(face):
    """One problem (no microphone, no internet …) must not switch Jarvis off silently."""
    while True:
        try:
            _listen(face)
        except Exception as problem:
            print("Problem:", problem)
            face.show("sleep", f"Problem: {type(problem).__name__}. See the terminal.")
            time.sleep(3)


def _listen(face):
    import numpy as np

    import ears
    import mouth
    face.show("think", "Loading. The first time takes a few minutes …")
    ears.to_text(np.zeros(ears.RATE, np.float32))   # load both models before the first question
    mouth.make("तैयार")
    while True:
        face.show("sleep", "")
        heard = ears.to_text(ears.record())
        question = called(heard) if heard else None
        if question is None:
            continue                                # someone else was talking
        if not question:
            face.show("speak", "जी, बोलिए।")
            mouth.say("जी, बोलिए।")
            face.show("listen")
            question = ears.to_text(ears.record())
        if not question:
            continue
        face.show("think", question)
        reply = answer(question)
        face.show("speak", reply)
        mouth.say(reply)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--type", action="store_true", help="type instead of talking")
    if p.parse_args().type:
        while (q := input("You: ").strip()):
            print("Jarvis:", answer(q))
        return
    from face import Face
    face = Face()
    threading.Thread(target=listen_forever, args=(face,), daemon=True).start()
    face.run()


if __name__ == "__main__":
    main()
