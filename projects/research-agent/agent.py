"""A small research agent. It decides by itself what to search, what to read and when it knows enough.
    python agent.py "Why do cats purr?"
Free: the AI model runs on your own computer with Ollama, the pages come from Wikipedia."""
import json
import re
import sys
import time
from pathlib import Path

import requests

import tools
from check import check

MODEL = "qwen3.5:4b"
OLLAMA = "http://localhost:11434/api/chat"
STEPS = 14                                                   # it must stop at some point

RULES = """You are a careful research assistant. You answer one question with the help of Wikipedia.
Do one thing at a time: search, read, note, then decide again.
- Search with 2 to 4 simple words, not with the whole question.
- A page comes back as numbered sentences. Save the numbers of the sentences that help to answer the question.
- Save only the 1 to 4 best sentences of a page. Also save what scientists do not know yet, or where they disagree.
- Read at least 2 different pages.
- Call finish when you have at least 5 good notes."""

WRITE = """Answer the question in simple English, in 5 to 7 short sentences. Use only the numbered quotes.
One idea in one sentence. Stay close to the words of the quote, and end the sentence with its number, like [3].
Say nothing that is not in a quote. If the quotes say that something is not sure, say that too. No title, no list."""


def tool(name, text, **need):
    return {"type": "function", "function": {"name": name, "description": text, "parameters": {
        "type": "object", "required": list(need), "properties": {k: {"type": "string", "description": v} for k, v in need.items()}}}}


TOOLS = [tool("search", "Search Wikipedia. Returns page titles.", query="2 to 4 words"),
         tool("read", "Read one Wikipedia page. Returns numbered sentences.", title="the exact title from a search", look_for="3 to 8 words that you are looking for on the page"),
         tool("note", "Save sentences from a page that you have read.", page="the title of the page", lines="the numbers of the 1 to 4 best sentences, like 12, 15"),
         tool("finish", "You know enough. Stop the research.")]


def think(messages, with_tools=True):
    """Send everything so far to the AI model and get its next message."""
    r = requests.post(OLLAMA, timeout=900, json={"model": MODEL, "messages": messages, "stream": False, "think": False,
                                                 "tools": TOOLS if with_tools else [], "options": {"temperature": 0.2, "num_ctx": 16384, "seed": 7}})
    r.raise_for_status()
    return r.json()["message"]


def do(name, args, seen):
    """Run the tool that the AI has chosen. The answer goes back to the AI."""
    if (key := (name, json.dumps(args, sort_keys=True))) in seen: return "You did this already. Do something else."
    seen.add(key)
    try:
        if name == "search": return tools.search(args["query"])
        if name == "read": return tools.read(args["title"], args["look_for"])
        if name == "note": return tools.note(args["page"], args["lines"])
    except KeyError as e: return f"The value {e} is missing."
    except requests.RequestException as e: seen.discard(key); return f"The internet did not answer: {type(e).__name__}. Try again."
    return f"There is no tool {name}."


def research(question, show=print):
    messages, seen = [{"role": "system", "content": RULES}, {"role": "user", "content": question}], set()
    for step in range(1, STEPS + 1):
        answer = think(messages); messages.append(answer)
        calls = answer.get("tool_calls") or []
        if not calls: messages.append({"role": "user", "content": "Use a tool. If you know enough, call finish."})
        for call in calls:
            name, args = str(call["function"].get("name")), call["function"].get("arguments")
            args = {k: str(v) for k, v in args.items() if v} if isinstance(args, dict) else {}   # a small model sometimes sends nonsense
            show(f"{step:>2}  {name:<7}{' | '.join(str(v) for v in args.values())}")
            if name == "finish":
                if len({n["page"] for n in tools.notes}) >= 2 and len(tools.notes) >= 5: return tools.notes
                result = f"Not yet. You have {len(tools.notes)} notes from {len({n['page'] for n in tools.notes})} pages. You need 5 notes from 2 pages."
            else: result = do(name, args, seen)
            messages.append({"role": "tool", "tool_name": name, "content": result})
    show(f"\nStopped after {STEPS} rounds.")
    return tools.notes


def write(question, notes, order=""):
    """A new, clean request: only the question and the quotes. So the report cannot use anything else."""
    quotes = "\n".join(f"[{i}] {n['quote']}" for i, n in enumerate(notes, 1))
    talk = [{"role": "system", "content": WRITE}, {"role": "user", "content": f"Question: {question}\n\nQuotes:\n{quotes}{order}"}]
    return re.sub(r"\s+", " ", think(talk, False).get("content") or "").strip()


def cited(sentence):
    """The quote numbers of a sentence, so the report does not say the same thing twice."""
    return re.findall(r"\[(\d+)\]", sentence)


def report(question, notes, show=print):
    """Write, check, repair once. What Python still cannot find in a quote is taken out."""
    quotes = [n["quote"] for n in notes]
    first = check(write(question, notes), quotes); good = [s for ok, s, _ in first if ok]; out = []
    bad = "\n".join(f"- {s} ({why})" for ok, s, why in first if not ok)
    if bad:
        show(f"\nPython found a problem, so the AI must repair it:\n{bad}")
        order = f"\n\nPython could not find these sentences in the quotes:\n{bad}\n\nWrite only these sentences again, one for each, closer to the words of a quote. Leave a sentence out if no quote says it."
        again = check(write(question, notes, order), quotes)
        for ok, s, why in again:
            if ok and cited(s) not in map(cited, good): good.append(s)
            else: out.append((s, "said already" if ok else why))
        left = sum(not ok for ok, *_ in first) - len(again)
        if left > 0: out.append((f"{left} sentence(s) that the AI dropped by itself", "no proof"))
    return good, out, first


def link(page): return "" if page.endswith(".txt") else f", https://en.wikipedia.org/wiki/{page.replace(' ', '_')}"      # your own files have no link


def main(question):
    start = time.time(); print("Question:", question, "\n")
    notes = research(question)
    if not notes: return print("\nNo notes, so no report. Try simpler words.")
    good, out, first = report(question, notes)
    text = " ".join(good); used = sorted({int(n) for n in cited(text)})
    sources = [f"[{i}] “{notes[i - 1]['quote']}” {notes[i - 1]['page']}{link(notes[i - 1]['page'])}" for i in used]
    print("\nReport\n" + text + "\n\n" + "\n".join(sources))
    for s, why in out: print("Taken out:", s, f"({why})")
    print(f"\n{len(good)} sentence(s), each with its quote. {len(out)} taken out. {time.time() - start:.0f} seconds.")
    Path("reports").mkdir(exist_ok=True)
    lines = [f"# {question}", "", text, "", "## Quotes (Wikipedia, CC BY-SA 4.0)", *sources, "", "A small AI model wrote this. Python compared the words, not the meaning. Read the quotes before you use it."]
    (Path("reports") / (re.sub(r"\W+", "-", question.lower()).strip("-")[:50] + ".md")).write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"question": question, "notes": notes, "good": good, "out": out, "first": first, "seconds": round(time.time() - start)}


if __name__ == "__main__":
    try: main(" ".join(sys.argv[1:]) or "Octopuses are colour-blind. How do they still match the colours around them?")
    except requests.RequestException: sys.exit(f"The AI model did not answer. Start Ollama, then run: ollama pull {MODEL}")
