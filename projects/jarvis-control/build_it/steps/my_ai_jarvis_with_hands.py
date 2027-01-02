"""The Jarvis of the first video, with the AI, and now with hands. New: import my_hands, ears.HINT, and the two lines below else."""
import mouth
import my_hands
import ears
import face
import ollama
import webbrowser
from datetime import datetime

TIME = ["समय", "टाइम"]
OPEN = ["यूट्यूब", "यूटयूब", "youtube"]
DATE = ["तारीख", "तारीख़", "डेट"]
RULE = "तुम्हारा नाम जार्विस है। आसान हिंदी में, दो छोटे वाक्यों में जवाब दो।"

ears.HINT = "जार्विस, नोटपैड खोलो। रिज़्यूमे खोलो।"

while True:
    text = ears.listen()
    face.show("You", text)

    if any(word in text for word in TIME):
        now = datetime.now()
        answer = f"अभी {now.hour} बजकर {now.minute} मिनट हुए हैं।"
    elif any(word in text for word in OPEN):
        webbrowser.open("https://www.youtube.com")
        answer = "यूट्यूब खोल रहा हूँ।"
    elif any(word in text for word in DATE):
        now = datetime.now()
        answer = f"आज {now.day} तारीख़ है, महीना {now.month}।"
    else:
        answer = my_hands.do(text)
        if not answer:
            talk = [{"role": "system", "content": RULE}, {"role": "user", "content": text}]
            reply = ollama.chat("gemma4:e2b", talk, think=False)
            answer = reply["message"]["content"]

    face.show("Jarvis", answer)
    mouth.say(answer)
