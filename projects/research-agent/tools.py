"""The hands of the agent: search, read, take a note. Three small Python functions."""
import html
import re

import requests

from check import ENOUGH, passage, words

API = "https://en.wikipedia.org/w/api.php"
# Wikipedia wants to know who is asking. Put your own project page or e-mail here.
HEADERS = {"User-Agent": "research-agent/1.0 (https://github.com/compukidsdgp-creator/pythonforai)"}

pages = {}                                                   # title -> the whole text of the page
notes = []                                                   # {"fact": ..., "page": ...}


def ask(**what):
    r = requests.get(API, params={"action": "query", "format": "json", "formatversion": 2, **what}, headers=HEADERS, timeout=20)
    r.raise_for_status()
    return r.json().get("query", {})


def search(query):
    """Search Wikipedia. Gives the titles of up to 5 pages."""
    found = ask(list="search", srsearch=query, srlimit=5).get("search", [])
    if not found: return "Nothing found. Use fewer and simpler words."
    return "\n".join(f"- {p['title']}: {html.unescape(re.sub('<[^>]+>', '', p['snippet']))}" for p in found)


def read(title, question, room=3500):
    """Read one page. Only the parts that fit the question go to the AI, because its memory is small."""
    page = (ask(prop="extracts", explaintext=1, redirects=1, titles=title).get("pages") or [{}])[0]
    text = page.get("extract", "")
    if not text: return f"There is no page {title}. Use a title from a search."
    pages[page["title"]] = text
    parts = [p.strip() for p in text.split("\n") if len(p) > 80]
    want = words(question)
    best = sorted(range(len(parts)), key=lambda i: -len(want & words(parts[i])))
    take, used = [], 0
    for i in best:
        if used + len(parts[i]) <= room: take.append(i); used += len(parts[i])
    return f"PAGE {page['title']}\n" + "\n".join(parts[i] for i in sorted(take))


def note(fact, page):
    """Keep one fact, together with the page it comes from."""
    if page not in pages: return f"You have not read {page}. Pages you have read: {', '.join(pages) or 'none'}"
    if any(n["fact"] == fact for n in notes): return "You have this note already."
    if passage(fact, pages[page])[0] < ENOUGH: return f"Not saved. I cannot find this in {page}. Save only what the page says, close to its words."
    notes.append({"fact": fact.strip(), "page": page})
    return f"Note {len(notes)} is saved."
