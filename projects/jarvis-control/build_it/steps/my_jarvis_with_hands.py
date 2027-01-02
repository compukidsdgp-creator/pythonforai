import ears
import face
import mouth
import my_hands
import webbrowser
from datetime import datetime

ears.HINT = "जार्विस, नोटपैड खोलो। रिज़्यूमे खोलो।"

while True:
    text = ears.listen()
    face.show("You", text)

    if "समय" in text or "टाइम" in text:
        now = datetime.now()
        answer = f"अभी {now.hour} बजकर {now.minute} मिनट हुए हैं।"
    elif "यूट्यूब" in text:
        webbrowser.open("https://www.youtube.com")
        answer = "यूट्यूब खोल रहा हूँ।"
    else:
        answer = my_hands.do(text) or "यह मुझे अभी नहीं आता।"

    face.show("Jarvis", answer)
    mouth.say(answer)
