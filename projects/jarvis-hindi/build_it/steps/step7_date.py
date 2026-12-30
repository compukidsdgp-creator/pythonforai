import mouth
import ears
import face
import ollama
from datetime import datetime

TIME = ["समय", "टाइम", "ताइम", "टाईम"]
DATE = ["तारीख", "तारीख़", "डेट"]
RULE = "दो छोटे वाक्यों में, आसान हिंदी में जवाब दो: "

while True:
    text = ears.listen()
    face.show("You", text)

    if any(word in text for word in TIME):
        now = datetime.now()
        answer = f"अभी {now.hour} बजकर {now.minute} मिनट हुए हैं।"
    elif any(word in text for word in DATE):
        now = datetime.now()
        answer = f"आज {now.day} तारीख़ है, महीना {now.month}।"
    else:
        reply = ollama.chat("gemma3:4b", [{"role": "user", "content": RULE + text}])
        answer = reply["message"]["content"]

    face.show("Jarvis", answer)
    mouth.say(answer)
