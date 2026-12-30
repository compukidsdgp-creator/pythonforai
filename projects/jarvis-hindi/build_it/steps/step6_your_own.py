import mouth
import ears
import face
import ollama
from datetime import datetime

TIME = ["समय", "टाइम"]
RULE = "तुम जार्विस हो, मेरे पाइथन टीचर। आसान हिंदी में एक मिसाल देकर समझाओ, कुल तीन छोटे वाक्य।"
mouth.VOICE = "hf_alpha"

while True:
    text = ears.listen()
    face.show("You", text)

    if any(word in text for word in TIME):
        now = datetime.now()
        answer = f"अभी {now.hour} बजकर {now.minute} मिनट हुए हैं।"
    else:
        talk = [{"role": "system", "content": RULE}, {"role": "user", "content": text}]
        reply = ollama.chat("gemma4:e2b", talk, think=False)
        answer = reply["message"]["content"]

    face.show("Jarvis", answer)
    mouth.say(answer)
