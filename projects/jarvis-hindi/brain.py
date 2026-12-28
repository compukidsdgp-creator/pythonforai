"""Brain: a small open AI model that runs on this laptop with Ollama. No key and no daily limit."""
import re

import requests

MODEL = "gemma3:4b"
URL = "http://localhost:11434/api/chat"
RULES = ("तुम एक मददगार हिंदी असिस्टेंट हो और तुम्हारा नाम जार्विस है। आसान बोलचाल की हिंदी में, ज़्यादा से ज़्यादा दो छोटे वाक्यों में जवाब दो। "
         "सूची, इमोजी या कोई निशान मत लगाओ। सवाल के शब्द थोड़े ग़लत लिखे हो सकते हैं, मतलब समझकर जवाब दो। "
         "जिस बात का जवाब न पता हो, सिर्फ़ उसी के लिए कहो: मुझे नहीं पता।")
memory = []


def clean(text):
    """Only words that can be spoken: no stars, hashes or emoji."""
    text = re.sub(r"[*#_`>]|[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]", "", text)
    return " ".join(text.split())


def think(question):
    messages = [{"role": "system", "content": RULES}, *memory[-6:], {"role": "user", "content": question}]
    try:
        r = requests.post(URL, json={"model": MODEL, "messages": messages, "stream": False,
                                     "options": {"temperature": 0.3, "num_predict": 160}}, timeout=180)
        if r.status_code == 404:
            return "मॉडल नहीं मिला। पहले ओलामा पुल वाली कमांड चलाइए।"
        r.raise_for_status()
        answer = clean(r.json()["message"]["content"])
    except requests.ConnectionError:
        return "मेरा दिमाग़ बंद है। पहले ओलामा चालू कीजिए।"
    except (requests.RequestException, KeyError, ValueError):
        return "जवाब नहीं बन पाया। एक बार फिर पूछिए।"
    if not answer:
        return "जवाब नहीं बन पाया। एक बार फिर पूछिए।"
    memory.extend([{"role": "user", "content": question}, {"role": "assistant", "content": answer}])
    return answer
