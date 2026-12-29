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
- Read at least 2 different pages.
- Save a note for every fact that helps to answer the question. One fact in one note, in your own words, only what the page says.
- Also note what scientists do not know yet, or where they disagree.
- Call finish when you have at least 5 good notes."""

WRITE = """Answer the question in simple English, in 5 to 7 short sentences. Use only these notes.
End every sentence with the number of its source, like [1]. If something is not known for sure, say so.
No title, no list."""


def tool(name, text, **need):
    return {"type": "function", "function": {"name": name, "description": text, "parameters": {
        "type": "object", "required": list(need), "properties": {k: {"type": "string", "description": v} for k, v in need.items()}}}}


TOOLS = [tool("search", "Search Wikipedia. Returns page titles.", query="2 to 4 words"),
         tool("read", "Read one Wikipedia page.", title="the exact title from a search"),
         tool("note", "Save one fact.", fact="one short sentence", page="the title of the page it comes from"),
         tool("finish", "You know enough. Stop the research.")]


def think(messages, with_tools=True):
    """Send everything so far to the AI model and get its next message."""
    r = requests.post(OLLAMA, timeout=900, json={"model": MODEL, "messages": messages, "stream": False, "think": False,
                                                 "tools": TOOLS if with_tools else [], "options": {"temperature": 0.2, "num_ctx": 16384}})
    r.raise_for_status()
    return r.json()["message"]


def do(name, args, question, seen):
    """Run the tool that the AI has chosen. The answer goes back to the AI."""
    if (key := (name, json.dumps(args, sort_keys=True))) in seen: return "You did this already. Do something else."
    seen.add(key)
    try:
        if name == "search": return tools.search(args["query"])
        if name == "read": return tools.read(args["title"], question)
        if name == "note": return tools.note(args["fact"], args["page"])
    except KeyError as e: return f"The value {e} is missing."
    except requests.RequestException as e: return f"The internet did not answer: {type(e).__name__}"
    return f"There is no tool {name}."


def research(question, show=print):
    messages, seen = [{"role": "system", "content": RULES}, {"role": "user", "content": question}], set()
    for step in range(1, STEPS + 1):
        answer = think(messages); messages.append(answer)
        calls = answer.get("tool_calls") or []
        if not calls: messages.append({"role": "user", "content": "Use a tool. If you know enough, call finish."})
        for call in calls:
            name, args = call["function"]["name"], call["function"]["arguments"]
            show(f"{step:>2}  {name:<7}{' | '.join(str(v) for v in args.values())}")
            if name == "finish":
                if len({n["page"] for n in tools.notes}) >= 2 and len(tools.notes) >= 5: return tools.notes
                result = f"Not yet. You have {len(tools.notes)} notes from {len({n['page'] for n in tools.notes})} pages. You need 5 notes from 2 pages."
            else: result = do(name, args, question, seen)
            messages.append({"role": "tool", "tool_name": name, "content": result})
    return tools.notes


def write(question, notes):
    """A second, clean request: only the question and the notes. So the report cannot use anything else."""
    names = list(dict.fromkeys(n["page"] for n in notes))
    listed = "\n".join(f"[{names.index(n['page']) + 1}] {n['fact']}" for n in notes)
    answer = think([{"role": "system", "content": WRITE}, {"role": "user", "content": f"Question: {question}\n\nNotes:\n{listed}"}], False)
    return re.sub(r"\s+", " ", answer["content"]).strip(), names


def main(question):
    start = time.time(); print("Question:", question, "\n")
    notes = research(question)
    if not notes: return print("\nNo notes, so no report. Try simpler words.")
    report, names = write(question, notes)
    result = check(report, [tools.pages[n] for n in names])
    print("\nReport\n" + report + "\n")
    for ok, sentence, reason in result: print("OK   " if ok else "CHECK", sentence, f"({reason})")
    links = [f"[{i}] {n}, Wikipedia, https://en.wikipedia.org/wiki/{n.replace(' ', '_')}" for i, n in enumerate(names, 1)]
    print("\n" + "\n".join(links)); print(f"\n{sum(ok for ok, *_ in result)} of {len(result)} sentences found in their source. {time.time() - start:.0f} seconds.")
    Path("reports").mkdir(exist_ok=True)
    lines = [f"# {question}", "", report, "", *(f"- Please check: {s} ({r})" for ok, s, r in result if not ok), "", "Sources (text under CC BY-SA 4.0):", *links]
    (Path("reports") / (re.sub(r"\W+", "-", question.lower()).strip("-")[:50] + ".md")).write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"question": question, "notes": notes, "report": report, "sources": names, "check": result, "seconds": round(time.time() - start)}


if __name__ == "__main__":
    main(" ".join(sys.argv[1:]) or "Octopuses are colour-blind. How do they still match the colours around them?")
