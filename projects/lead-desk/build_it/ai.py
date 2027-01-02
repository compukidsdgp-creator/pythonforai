"""The AI that sorts, ready to use:  ai.sort("5 kurtas before 20 February")  gives  hot, warm or cold
It runs on this computer (Ollama), so no message of a customer leaves it. Every answer is kept in sorted.json, so the same message is never asked twice.
ai.decide(message, "hot"): a person decides, and the AI never changes that again."""
import json
import os
from pathlib import Path

import requests

MODEL, OLLAMA = "gemma4:e2b", "http://localhost:11434/api/chat"
SHOP = "clothing shop"                                         # your own shop:  "sweet shop", "coaching centre", "salon"
MEMORY = Path(__file__).resolve().parent / "sorted.json"
RULES = f"""You sort messages that customers write to a {SHOP} in India. They mix English and Hindi.
hot: wants to buy soon. There is a date, a number of pieces, or a clear wish to order.
warm: interested. Asks about price, range, size, colour, delivery or a service of the shop, but no date and no order.
cold: no wish to buy now. Only looking, a job, selling something to the shop, or nothing to do with a {SHOP}."""
FORM = {"type": "object", "required": ["heat"], "properties": {"heat": {"type": "string", "enum": ["hot", "warm", "cold"]}}}


def memory():
    try:
        return json.loads(MEMORY.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def keep(message, heat, who):
    new = memory() | {message: [heat, who]}
    part = MEMORY.with_suffix(f".{os.getpid()}")
    part.write_text(json.dumps(new, ensure_ascii=False, indent=1), encoding="utf-8")
    part.replace(MEMORY)


def sort(message):
    message = str(message).strip()
    if message in (known := memory()):
        return known[message][0]
    try:
        r = requests.post(OLLAMA, timeout=300, json={"model": MODEL, "stream": False, "think": False, "format": FORM, "keep_alive": "30m", "options": {"temperature": 0, "seed": 7},
                                                     "messages": [{"role": "system", "content": RULES}, {"role": "user", "content": message[:1000]}]})
    except requests.RequestException:
        raise RuntimeError("Ollama does not answer. DO THIS: open the Ollama app, then try again.") from None
    if r.status_code == 404:
        raise RuntimeError(f"The model is missing. DO THIS: ollama pull {MODEL}")
    r.raise_for_status()
    heat = json.loads(r.json()["message"]["content"])["heat"]
    keep(message, heat, "AI")
    return heat


def decide(message, heat):
    """A person has decided."""
    keep(str(message).strip(), heat, "person")


if __name__ == "__main__":
    for text in ("8 lehengas chahiye, 10 March se pehle", "Cotton saree ka price kya hai?", "Nice collection!"):
        print(sort(text), "|", text)
