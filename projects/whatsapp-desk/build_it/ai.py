"""The AI that picks, ready to use:  ai.pick("Sunday ko khula hai?", ANSWERS)  gives the title of one answer, or None.
It runs on this computer (Ollama). It never writes a word to a customer: it only says which of YOUR answers fits. None means: a person must answer."""
import json

import requests

MODEL, OLLAMA = "gemma4:e2b", "http://localhost:11434/api/chat"
SHOP = "clothing shop"
RULES = """You sort messages of customers of a {shop}. They mix English and Hindi, often in English letters.
Below are the only answers that the shop has. Pick the number of the one answer that fully answers the message.
Pick 0 when: no answer fits fully, the message asks two different things, it is an order, a complaint, a question about one special order, a wish for a discount,
or anything that is not about these answers. When you are not sure, pick 0. A person will then help."""


def pick(text, answers):
    titles = list(answers)
    listed = "\n".join(f"{i}. {t}: {answers[t]}" for i, t in enumerate(titles, 1))
    form = {"type": "object", "required": ["answer"], "properties": {"answer": {"type": "integer", "minimum": 0, "maximum": len(titles)}}}
    try:
        r = requests.post(OLLAMA, timeout=300, json={"model": MODEL, "stream": False, "think": False, "format": form, "keep_alive": "30m", "options": {"temperature": 0, "seed": 7},
                                                     "messages": [{"role": "system", "content": RULES.format(shop=SHOP) + "\n\n" + listed}, {"role": "user", "content": str(text)[:1000]}]})
    except requests.RequestException:
        raise RuntimeError("Ollama does not answer. DO THIS: open the Ollama app, then try again.") from None
    if r.status_code == 404:
        raise RuntimeError(f"The model is missing. DO THIS: ollama pull {MODEL}")
    r.raise_for_status()
    n = json.loads(r.json()["message"]["content"])["answer"]
    return titles[n - 1] if type(n) is int and 1 <= n <= len(titles) else None


if __name__ == "__main__":
    print(pick("Sunday ko khula hai?", {"opening hours": "10 am to 8 pm, also on Sunday", "delivery": "2 days, 40"}))
