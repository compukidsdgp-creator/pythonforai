"""The hands of the agent: search, read, take a note. Three small Python functions."""
import html
import re

import requests

from check import words

API = "https://en.wikipedia.org/w/api.php"
# Wikipedia wants to know who is asking. Put your own project page or e-mail here.
HEADERS = {"User-Agent": "research-agent/1.0 (https://github.com/compukidsdgp-creator/pythonforai)"}

BEST = 4                                                     # more notes at once make a small AI model careless
pages = {}                                                   # title -> the sentences of the page
notes = []                                                   # {"quote": ..., "page": ..., "line": ...}


def ask(**what):
    r = requests.get(API, params={"action": "query", "format": "json", "formatversion": 2, **what}, headers=HEADERS, timeout=20)
    r.raise_for_status()
    return r.json().get("query", {})


def search(query):
    """Search Wikipedia. Gives the titles of up to 5 pages."""
    found = ask(list="search", srsearch=query, srlimit=5).get("search", [])
    if not found: return "Nothing found. Use fewer and simpler words."
    return "\n".join(f"- {p['title']} ({html.unescape(re.sub('<[^>]+>', '', p['snippet']))})" for p in found)


def cut(text):
    """Cut a page into sentences. Headings and very short lines are left out."""
    text = re.sub(r"\b([A-Z]|e\.g|i\.e|cf|al|c|ca|sp|spp|vs|Dr|St)\.\s", "\\1.\x00", text)
    return [s.strip().replace("\x00", " ") for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\"'(])|\n+", text) if len(s) > 40 and not s.startswith("=")]


def read(title, look_for, room=3000):
    """Read one page. Python numbers the sentences. Only those that fit go to the AI, because its memory is small."""
    page = (ask(prop="extracts", explaintext=1, redirects=1, titles=title).get("pages") or [{}])[0]
    if not page.get("extract"): return f"There is no page {title}. Use a title from a search."
    lines = pages[page["title"]] = cut(page["extract"])
    want = words(look_for)
    score = lambda i: 2 * len(want & words(lines[i])) + sum(len(want & words(lines[k])) for k in (i - 1, i + 1) if 0 <= k < len(lines))
    take, used = [], 0
    for i in sorted(range(len(lines)), key=score, reverse=True):
        if not score(i) or used + len(lines[i]) > room: break
        take.append(i); used += len(lines[i])
    if not take: return f"The page {page['title']} says nothing about: {look_for}"
    return numbered(page["title"], sorted(take))


def numbered(title, which=None):
    """The sentences of a page with their numbers, the way the AI gets to see them."""
    return f"PAGE {title}\n" + "\n".join(f"{i + 1}: {pages[title][i]}" for i in (range(len(pages[title])) if which is None else which))


def note(page, lines):
    """Keep sentences of a page. The AI gives only their numbers, so a note is always a real quote."""
    if page not in pages: return f"You have not read {page}. Pages you have read: {', '.join(pages) or 'none'}"
    said, wanted = [], [int(n) for n in re.findall(r"\d+", str(lines))]
    if len(wanted) > BEST: said.append(f"Only {BEST} at a time, the first ones count.")
    for n in wanted[:BEST]:
        if not 1 <= n <= len(pages[page]): said.append(f"There is no sentence {n}.")
        elif any(x["page"] == page and x["line"] == n for x in notes): said.append(f"You have sentence {n} already.")
        else: notes.append({"quote": pages[page][n - 1], "page": page, "line": n}); said.append(f"Sentence {n} is saved.")
    return " ".join(said or ["Give the numbers of the sentences."]) + f" You have {len(notes)} notes from {len({x['page'] for x in notes})} pages."
