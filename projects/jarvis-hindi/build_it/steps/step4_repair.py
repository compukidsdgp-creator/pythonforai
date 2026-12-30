import mouth
import ears
from datetime import datetime

TIME = ["समय", "समें", "टाइम", "ताइम", "ताईम"]

text = ears.listen()
print("You:", text)

if any(word in text for word in TIME):
    now = datetime.now()
    answer = f"अभी {now.hour} बजकर {now.minute} मिनट हुए हैं।"
else:
    answer = "यह मुझे नहीं आता।"

print("Jarvis:", answer)
mouth.say(answer)
