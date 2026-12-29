"""The first try, only for the record: here the AI WROTE the three lines itself. Every number was in the story, but some meanings were wrong. See first_try.json.
Before a call: the AI on this computer reads the whole story and writes three short lines for the owner.
Python then checks every number in them against the story. A line with a number that is not there is thrown away."""
import json
import re
from datetime import date

import sys
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import crm

MODEL, OLLAMA = "qwen3.5:4b", "http://localhost:11434/api/chat"
RULES = """You help the owner of a clothing shop before a phone call. You get the story of one customer, the newest line first.
Write three short lines in simple English, each at most 14 words:
wants: what the customer wants to buy
last: what happened last
care: one thing to be careful about, for example a date, a complaint or a wish
A planned step has not happened yet. Never write that it is done.
Use only facts from the story. Copy numbers and dates exactly. If something is not in the story, write "not known"."""
KEYS = ("wants", "last", "care")
FORM = {"type": "object", "required": list(KEYS), "properties": {k: {"type": "string"} for k in KEYS}}


def text(con, customer):
    """What the AI gets to read. No phone number and no email address: it does not need them."""
    lines = [f"{d['what']}: {crm.STAGES[d['stage']]}, {crm.rupees(d['value'])}" + (f", planned for {d['next_on']}: {d['next_step']}" if d["next_on"] else "") for d in crm.deals(con, customer)]
    story = [f"{s['at'][:10]} {s['kind']}: {s['note']}" for s in crm.story(con, customer) if s["kind"] not in ("permission", "mail")][:25]
    return f"Today is {date.today()}.\nDeals:\n" + "\n".join(lines) + "\n\nStory:\n" + "\n".join(story)


WORDS = "one two three four five six seven eight nine ten eleven twelve".split()


def figures(t):
    """'₹2,450 for 5 kurta' -> {'2450', '5'}. Small numbers in words count too."""
    t = re.sub(r"(?<=\d),(?=\d)", "", t.lower())
    return {n.lstrip("0") or "0" for n in re.findall(r"\d+", t)} | {str(i + 1) for i, w in enumerate(WORDS[1:], 1) if re.search(rf"\b{w}\b", t)}


def check(answer, story):
    """Keep the lines whose numbers are all in the story."""
    known = figures(story)
    good, bad = {}, {}
    for k in KEYS:
        line = " ".join(str(answer.get(k, "")).split())[:140]
        if line and "not known" not in line.lower():
            (good if figures(line) <= known else bad)[k] = line
    return good, bad


def think(story):
    r = requests.post(OLLAMA, timeout=300, json={"model": MODEL, "stream": False, "think": False, "format": FORM, "options": {"temperature": 0, "seed": 7},
                                                 "messages": [{"role": "system", "content": RULES}, {"role": "user", "content": story[:6000]}]})
    r.raise_for_status()
    return json.loads(r.json()["message"]["content"])


def before_call(con, customer):
    """Returns (good lines, lines thrown away). The story below stays the truth, the AI only helps to read it faster."""
    story = text(con, customer)
    return check(think(story), story)
