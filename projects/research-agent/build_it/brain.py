"""The brain: a free AI model on your own computer (Ollama). Nothing is sent to an AI company.
think(talk)            the AI answers with a text
think(talk, TOOLS)     the AI chooses the next step: a name and a few words"""
import json
import re

import requests

MODEL = "gemma4:e2b"                                          # the same model as in the Jarvis video
OLLAMA = "http://localhost:11434/api/chat"
PLAIN = "Answer in simple English, in 3 short sentences. No title, no list."
RULES = """You are a careful research assistant. You answer one question with the help of Wikipedia.
Do one thing at a time, always with a tool:
1. search with 2 to 4 simple words. 2. read a page from the search. 3. note the numbers of the 1 to 3 sentences that help most.
Then search or read another page, and note again. When you have 4 notes from 2 pages, use finish."""
WRITE = """Answer the question in simple English, in 4 or 5 short sentences. Use only the numbered quotes.
One idea in one sentence. Stay close to the words of the quote, and end every sentence with its number, like [2].
Say nothing that is not in a quote. If a quote says "may" or "might", say that too. No title, no list."""


class Step:
    """What the AI wants to do next."""
    def __init__(self, name, words):
        self.name, self.words = name, words

    def __str__(self):
        return f"{self.name}: {' | '.join(str(w) for w in self.words.values())}"


def ask(messages, tools=None):
    """One request to Ollama. The answer comes back as a dictionary."""
    for seed in (7, 8, 9):                                    # a small model sometimes writes nonsense: then once more, a little different
        try:
            r = requests.post(OLLAMA, timeout=900, json={"model": MODEL, "messages": messages, "tools": tools or [], "stream": False, "think": False, "keep_alive": "30m",
                                                         "options": {"temperature": 0 if seed == 7 else 0.5, "seed": seed, "num_ctx": 8192}})
        except requests.ConnectionError:
            raise SystemExit("The brain does not answer. DO THIS: start Ollama, then run the program again.")
        except requests.Timeout:
            raise SystemExit("The brain needs more than 15 minutes. DO THIS: close other programs, the memory may be full. Then run it again.")
        if r.status_code == 404:
            raise SystemExit(f"The model is missing. DO THIS: ollama pull {MODEL}")
        if r.ok:
            return r.json()["message"]
    raise SystemExit("The brain could not think: " + r.text[:200] + "\nDO THIS: close other programs, the memory may be full. Then run it again.")


def messages(talk, rules):
    """Your list, in the form that Ollama wants. What comes after a Step is the result of this step."""
    out, last = [{"role": "system", "content": rules}], None
    for x in talk:
        if isinstance(x, Step):
            out.append({"role": "assistant", "content": "", "tool_calls": [{"function": {"name": x.name, "arguments": x.words}}]})
        elif isinstance(last, Step):
            out.append({"role": "tool", "tool_name": last.name, "content": str(x)})
        else:
            out.append({"role": "user", "content": str(x)})
        last = x
    return out


def think(talk, tools=None):
    own = [t["function"]["name"] for t in tools or [] if t["function"]["name"] not in ("search", "read", "note", "finish")]
    first = f"\nThe user has made a tool of his own: {', '.join(own)}. Use it first, before search, and note the sentences that help." if own else ""
    a = ask(messages(talk, RULES + first if tools else PLAIN), tools)
    if not tools:
        return (a.get("content") or "").strip()
    call = (a.get("tool_calls") or [{}])[0].get("function") or {}
    words = call.get("arguments")
    words = json.loads(words) if isinstance(words, str) else words or {}
    return Step(call.get("name") or "nothing", {k: str(v) for k, v in words.items()})


def report(question, notes):
    """A fresh request: only the question and the notes, so nothing else can come in."""
    quotes = "\n".join(f"[{i}] {n.text}" for i, n in enumerate(notes, 1))
    a = ask([{"role": "system", "content": WRITE}, {"role": "user", "content": f"Question: {question}\n\nQuotes:\n{quotes}"}])
    return re.sub(r"\s+", " ", a.get("content") or "").strip()
