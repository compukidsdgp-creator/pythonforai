import mouth
import ears
import ollama
from datetime import datetime

TIME = ["समय", "समें", "टाइम", "ताइम", "ताईम"]
RULE = "दो छोटे वाक्यों में, आसान हिंदी में जवाब दो: "

while True:
    text = ears.listen()
    print("You:", text)

    if any(word in text for word in TIME):
        now = datetime.now()
        answer = f"अभी {now.hour} बजकर {now.minute} मिनट हुए हैं।"
    else:
        reply = ollama.chat("gemma3:4b", [{"role": "user", "content": RULE + text}])
        answer = reply["message"]["content"]

    print("Jarvis:", answer)
    mouth.say(answer)
