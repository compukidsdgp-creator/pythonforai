import mouth
import ears
import face
import ollama
import webbrowser
from datetime import datetime

TIME = ["समय", "टाइम"]
OPEN = ["यूट्यूब", "यूटयूब", "youtube"]
RULE = "तुम जार्विस हो, मेरे पाइथन टीचर। आसान हिंदी में एक मिसाल देकर समझाओ, कुल तीन छोटे वाक्य।"
mouth.VOICE = "hf_alpha"

while True:
    text = ears.listen()
    face.show("You", text)

    if any(word in text for word in TIME):
        now = datetime.now()
        answer = f"अभी {now.hour} बजकर {now.minute} मिनट हुए हैं।"
    elif any(word in text for word in OPEN):
        webbrowser.open("https://www.youtube.com")
        answer = "यूट्यूब खोल रहा हूँ।"
    else:
        talk = [{"role": "system", "content": RULE}, {"role": "user", "content": text}]
        reply = ollama.chat("gemma4:e2b", talk, think=False)
        answer = reply["message"]["content"]

    face.show("Jarvis", answer)
    mouth.say(answer)
