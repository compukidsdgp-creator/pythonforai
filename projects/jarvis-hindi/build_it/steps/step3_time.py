import mouth
import ears
from datetime import datetime

text = ears.listen()
print("You:", text)

if "समय" in text:
    now = datetime.now()
    answer = f"अभी {now.hour} बजकर {now.minute} मिनट हुए हैं।"
else:
    answer = "यह मुझे नहीं आता।"

print("Jarvis:", answer)
mouth.say(answer)
