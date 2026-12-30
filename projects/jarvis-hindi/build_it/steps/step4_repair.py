import mouth
import ears
import face
from datetime import datetime

TIME = ["समय", "टाइम", "ताइम", "टाईम"]

text = ears.listen()
face.show("You", text)

if any(word in text for word in TIME):
    now = datetime.now()
    answer = f"अभी {now.hour} बजकर {now.minute} मिनट हुए हैं।"
else:
    answer = "यह मुझे नहीं आता।"

face.show("Jarvis", answer)
mouth.say(answer)
