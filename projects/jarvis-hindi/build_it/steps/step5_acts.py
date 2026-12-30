import mouth
import ears
import face
import webbrowser
from datetime import datetime

TIME = ["समय", "टाइम"]
OPEN = ["यूट्यूब", "यूटयूब", "youtube"]

text = ears.listen()
face.show("You", text)

if any(word in text for word in TIME):
    now = datetime.now()
    answer = f"अभी {now.hour} बजकर {now.minute} मिनट हुए हैं।"
elif any(word in text for word in OPEN):
    webbrowser.open("https://www.youtube.com")
    answer = "यूट्यूब खोल रहा हूँ।"
else:
    answer = "यह मुझे नहीं आता।"

face.show("Jarvis", answer)
mouth.say(answer)
