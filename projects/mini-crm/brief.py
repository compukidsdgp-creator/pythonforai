"""Before a call: which three lines of a long story matter most?
The AI on this computer only points at lines. It never writes one: what you see are your own notes, word for word."""
import json

import requests

import crm
import shop

MODEL, OLLAMA = "qwen3.5:4b", "http://localhost:11434/api/chat"
RULES = f"""You help the owner of a {shop.CLIENT.get('kind', 'clothing shop')} before a phone call with one customer. You get the numbered notes about this customer, the newest note first.
Pick the 3 notes that the owner must read before the call. The most important first:
1. a complaint, a promise of the shop, or a wish that is easy to get wrong
2. a limit: money, date, size, colour, material, or when to call
3. what the customer wants now
Leave out thanks, greetings and what is finished. Answer only with the numbers of the notes."""
FORM = {"type": "object", "required": ["notes"], "properties": {"notes": {"type": "array", "items": {"type": "integer"}, "minItems": 1, "maxItems": 3}}}


def notes(con, customer):
    """What people said and wrote. No phone number and no email address of the card: the AI does not need them."""
    return [s for s in crm.story(con, customer) if s["kind"] in ("enquiry", "talk")][:40]


def think(lines):
    """Ask the AI model on this computer. It gives back numbers of notes."""
    text = "\n".join(f"{i}. {x}" for i, x in enumerate(lines, 1))
    r = requests.post(OLLAMA, timeout=300, json={"model": MODEL, "stream": False, "think": False, "format": FORM, "options": {"temperature": 0, "seed": 7, "num_ctx": 8192},
                                                 "messages": [{"role": "system", "content": RULES}, {"role": "user", "content": text}]})
    r.raise_for_status()
    return json.loads(r.json()["message"]["content"])["notes"]


def check(picked, count):
    """Only numbers of notes that exist, each one once, at most three."""
    out = []
    for n in picked if isinstance(picked, list) else []:
        if type(n) is int and 1 <= n <= count and n not in out:
            out.append(n)
    return out[:3]


def before_call(con, customer):
    """The three notes, exactly as they were written. A short story needs no AI."""
    all_ = notes(con, customer)
    if len(all_) <= 3:
        return all_
    return [all_[n - 1] for n in check(think([s["note"] for s in all_]), len(all_))]
