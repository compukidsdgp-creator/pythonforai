"""The hands: search Wikipedia, read a page, keep a note. Plain Python, no AI.
use(step)     does what the AI has chosen, and gives the result as a text
add(tool)     gives the agent a tool that you wrote yourself. It can keep notes from it, too
show(number)  opens the page of this proof in your browser and marks the sentence"""
import html
import inspect
import re
import time
import webbrowser
from urllib.parse import quote

import requests

from proof import words

API = "https://en.wikipedia.org/w/api.php"
HEADERS = {"User-Agent": "my-research-agent/1.0 (https://github.com/compukidsdgp-creator/pythonforai)"}      # Wikipedia wants to know who asks
ENOUGH = 4                                                   # so many notes, from 2 pages, before the agent may finish
pages, notes, mine, done = {}, [], {}, []
fresh = []                                                   # the page that was read last, as long as there is no note from it


class Note:
    """One real sentence, and where it stands."""
    def __init__(self, text, page):
        self.text, self.page = text, page

    def __str__(self):
        return f"{self.text} ({self.page})"


def tool(name, text, **need):
    return {"type": "function", "function": {"name": name, "description": text, "parameters": {
        "type": "object", "required": list(need), "properties": {k: {"type": "string", "description": v} for k, v in need.items()}}}}


TOOLS = [tool("search", "Search Wikipedia. Gives the titles of pages.", query="2 to 4 simple words"),
         tool("read", "Read one Wikipedia page. Gives sentences with numbers.", title="the exact title from a search", look_for="3 to 6 words that you look for on the page"),
         tool("note", "Keep the best sentences of the page that you have just read.", page="the title of the page", lines="1 to 3 sentence numbers, like 12, 15"),
         tool("finish", "You have enough notes. Stop.")]


def add(own):
    """Your own function becomes a tool. Its name and its first line of text tell the AI what it is for."""
    need = list(inspect.signature(own).parameters)
    mine[own.__name__] = own
    TOOLS.insert(0, tool(own.__name__, inspect.getdoc(own) or own.__name__, **{k: k for k in need}))


def use(step):
    """Do the step. The same step twice brings nothing new, so the agent gets a hint."""
    w = step.words
    key = (step.name, *map(str.lower, w.values()))
    if step.name in ("search", "read", "note") and key in done:
        return "You did this already. Do something else."
    done.append(key)
    try:
        if step.name in mine:
            need = list(inspect.signature(mine[step.name]).parameters)
            given = [w.get(k, " ".join(w.values())) for k in need]      # a small model sometimes forgets a name
            pages[step.name] = [x.strip() for x in str(mine[step.name](*given)).splitlines() if x.strip()]
            return numbered(step.name, range(len(pages[step.name])))
        if step.name == "search":
            return search(w["query"])
        if step.name == "read":
            return read(w["title"], w.get("look_for", ""))
        if step.name == "note":
            return note(w["page"], w["lines"])
        if step.name == "finish":
            n, p = len(notes), len({x.page for x in notes})
            if n >= ENOUGH and p >= 2:
                return "finished"
            return f"Not yet. First use note: page {fresh[-1]}, and the numbers of its best sentences." if fresh else f"Not yet. You have {n} notes from {p} pages. Now search with another word, and read a page that is not {' or '.join(pages) or 'known'}."
    except KeyError as e:
        return f"The word {e} is missing. Try again."
    except requests.RequestException:
        done.remove(key)
        return "The internet did not answer. Try again."
    return f"Use the tool note now: page {fresh[-1]}, and the numbers of its best sentences." if fresh else "Use one of your tools: search, read or note. Search with another word."


def get(**what):
    for wait in (1, 3, 0):
        r = requests.get(API, params={"action": "query", "format": "json", "formatversion": 2, **what}, headers=HEADERS, timeout=20)
        r.raise_for_status()
        if "error" not in r.json():
            return r.json().get("query", {})
        time.sleep(wait)                                     # Wikipedia is busy: a short rest, then again
    raise requests.RequestException("Wikipedia is busy")


def search(query):
    found = get(list="search", srsearch=query, srlimit=5).get("search", [])
    if not found:
        return "Nothing found. Use fewer and simpler words."
    return "Pages: " + ", ".join(p["title"] for p in found) + ". Read one of them."


def cut(text):
    """A page becomes a list of sentences. Headings and very short lines stay out."""
    text = re.sub(r"\b([A-Z]|e\.g|i\.e|cf|al|c|ca|sp|spp|vs|Dr|St)\.\s", "\\1.\x00", html.unescape(text))
    return [s.strip().replace("\x00", " ") for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\"'(])|\n+", text) if len(s) > 40 and not s.startswith("=")]


def read(title, look_for, room=2400):
    """Python numbers every sentence. Only the sentences that fit go to the AI, because its memory is small."""
    page = (get(prop="extracts", explaintext=1, redirects=1, titles=title).get("pages") or [{}])[0]
    if not page.get("extract"):
        return f"There is no page {title}. Use a title from a search."
    lines = pages[page["title"]] = cut(page["extract"])
    want = words(look_for + " " + title)
    near = lambda i: [k for k in (i - 1, i + 1) if 0 <= k < len(lines)]
    score = {i: 2 * len(want & words(x)) + sum(len(want & words(lines[k])) for k in near(i)) for i, x in enumerate(lines)}
    take, used = [], 0
    for i in sorted(score, key=score.get, reverse=True):
        if take and (not score[i] or used + len(lines[i]) > room):
            break
        take.append(i)
        used += len(lines[i])
    return numbered(page["title"], sorted(take))


def numbered(page, which):
    fresh[:] = [page]
    return f"Page {page}, sentences with numbers:\n" + "\n".join(f"{i + 1}: {pages[page][i]}" for i in which) + "\nNow note the best numbers."


def note(page, lines):
    """The AI gives only numbers. So every note is a real sentence, letter by letter."""
    page = next((p for p in pages if p.lower() == page.strip().lower()), None)
    if not page:
        return f"You have not read this page. You have read: {', '.join(pages) or 'nothing'}."
    fresh.clear()
    new = [int(n) for n in re.findall(r"\d+", lines)][:3]
    new = [pages[page][n - 1] for n in new if 0 < n <= len(pages[page])]
    new = [t for t in dict.fromkeys(new) if t not in [x.text for x in notes]]
    notes.extend(Note(t, page) for t in new)
    n, p = len(notes), len({x.page for x in notes})
    return f"Kept {len(new)}. You have {n} notes from {p} pages." + (" That is enough. Use finish." if n >= ENOUGH and p >= 2 else " Now search or read ANOTHER page." if n >= 2 else "")


def link(note):
    """The address of the page, and behind #:~:text= the first and the last words. The browser looks for them and marks the sentence."""
    w = note.text.split()
    a, b = " ".join(w[:5]), " ".join(w[-4:])
    safe = lambda t: quote(t, safe="").replace("-", "%2D")
    part = safe(note.text) if len(w) < 10 else f"{safe(a)},{safe(b)}"
    return f"https://en.wikipedia.org/wiki/{quote(note.page.replace(' ', '_'))}#:~:text={part}"


def show(number):
    """Number 1 is the first note, the [1] in the report."""
    number = str(number).strip()
    if not number.isdigit() or not 0 < int(number) <= len(notes):
        print(f"There is no proof {number}. You have {len(notes)}.")
        return
    note = notes[int(number) - 1]
    print("Proof:", note)
    if note.page not in mine:
        webbrowser.open(link(note))
