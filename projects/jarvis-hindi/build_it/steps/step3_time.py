import mouth
import ears
import face
from datetime import datetime

text = ears.listen()
face.show("You", text)

if "समय" in text:
    now = datetime.now()
    answer = f"अभी {now.hour} बजकर {now.minute} मिनट हुए हैं।"
else:
    answer = "यह मुझे नहीं आता।"

face.show("Jarvis", answer)
mouth.say(answer)
