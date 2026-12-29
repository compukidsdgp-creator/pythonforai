"""The brain of the WhatsApp desk. A message comes in, and one of three things happens:
the bot sends an answer that the owner wrote, or a person is called, or nothing is sent.
The AI only picks the number of an answer. It never writes to a customer."""
import hashlib
import hmac
import json
import re
from datetime import datetime, timedelta
from pathlib import Path

import requests

import shop

ANSWERS = Path(__file__).with_name("answers.md")
MODEL, OLLAMA = "qwen3.5:4b", "http://localhost:11434/api/chat"
WINDOW = timedelta(hours=24)                                   # Meta: free text only within 24 hours after the customer's last message
FRESH = timedelta(hours=1)                                     # an older message is for a person. Meta repeats missed messages for up to 7 days
MONTH_CAP = 900                                                # Meta gives 1,000 free replies a month for each number. The bot stops before that
PER_CHAT = 12                                                  # bot answers in one chat in one day, so two bots cannot talk forever
HELLO = "This is an automatic answer. Write PERSON to reach a human."
CALLED = "Thank you. A person from the shop will answer you here."
NO_TEXT = "(a picture, a voice message or a file)"
STOPPED = "All right, no more messages from us. Write START if you need us again."
# These words always call a person, before the AI is asked. Our test showed why: "The kurta I got yesterday is torn" got the exchange rules.
TROUBLE = ("torn", "broken", "damaged", "defect", "refund", "money back", "complaint", "wrong size", "phata", "fata", "toota", "kharab", "paise wapas", "paisa wapas", "shikayat")
TABLES = """
CREATE TABLE IF NOT EXISTS chats (id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES customers, user_id TEXT UNIQUE, number TEXT, mode TEXT NOT NULL DEFAULT 'bot' CHECK (mode IN ('bot', 'person', 'stop')), last_in TEXT);
CREATE INDEX IF NOT EXISTS chats_number ON chats (number);
CREATE TABLE IF NOT EXISTS chat_lines (id INTEGER PRIMARY KEY, chat_id INTEGER NOT NULL REFERENCES chats, meta_id TEXT UNIQUE, by TEXT NOT NULL CHECK (by IN ('customer', 'bot', 'person')), text TEXT NOT NULL,
  answer TEXT, status TEXT NOT NULL CHECK (status IN ('new', 'working', 'done', 'sending', 'sent', 'failed')), at TEXT NOT NULL);
"""


def connect(path=None):
    return shop.connect(TABLES, path)


# ---- the door: is this really from Meta?
def genuine(body, header, secret):
    """Meta signs every message with your app secret. No right signature, no entry."""
    mine = "sha256=" + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    return bool(secret) and hmac.compare_digest(mine.encode(), (header or "").encode())


def read(data):
    """All customer messages in one delivery of Meta: (id, user_id, number, name, text or None, time)."""
    for entry in data.get("entry", []):
        for change in entry.get("changes", []):
            v = change.get("value", {})
            names = {c.get("user_id") or c.get("wa_id"): c.get("profile", {}).get("name") for c in v.get("contacts", [])}
            for m in v.get("messages", []):
                if m.get("type") == "system" or not m.get("id"):
                    continue
                who, number = m.get("from_user_id"), m.get("from")           # somebody with a username can come without a number
                if who or number:
                    text = m["text"]["body"] if m.get("type") == "text" else None
                    yield m["id"], who, number, names.get(who or number) or names.get(number) or "WhatsApp customer", text, datetime.fromtimestamp(int(m["timestamp"]))


def reports(data):
    """What became of our own messages: (id, sent / delivered / read / failed)."""
    for entry in data.get("entry", []):
        for change in entry.get("changes", []):
            for s in change.get("value", {}).get("statuses", []):
                yield s.get("id"), s.get("status")


# ---- save first, think later
def save(con, meta_id, user_id, number, name, text, at):
    """Returns the id of the new line, or None when Meta sent the same message again."""
    with con:
        con.execute("BEGIN IMMEDIATE")
        if con.execute("SELECT 1 FROM chat_lines WHERE meta_id = ?", (meta_id,)).fetchone():
            return None
        c = (user_id and con.execute("SELECT * FROM chats WHERE user_id = ?", (user_id,)).fetchone()) or (
            number and con.execute("SELECT * FROM chats WHERE number = ? AND (user_id IS NULL OR ? IS NULL) ORDER BY id DESC", (number, user_id)).fetchone())
        stamp = at.isoformat(timespec="seconds")
        if c:
            chat = c["id"]
            con.execute("UPDATE chats SET user_id = coalesce(user_id, ?), number = coalesce(?, number), last_in = max(coalesce(last_in, ''), ?) WHERE id = ?", (user_id, number, stamp, chat))
        else:
            tel = shop.phone(number)
            who = shop.customer(con, name[:60], tel) if tel else con.execute("INSERT INTO customers (name, created) VALUES (?, ?)", (name[:60], shop.now())).lastrowid
            chat = con.execute("INSERT INTO chats (customer_id, user_id, number, last_in) VALUES (?, ?, ?, ?)", (who, user_id, number, stamp)).lastrowid
        said = text if text is not None else NO_TEXT
        line = con.execute("INSERT INTO chat_lines (chat_id, meta_id, by, text, status, at) VALUES (?, ?, 'customer', ?, 'new', ?)", (chat, meta_id, said, stamp)).lastrowid
        _story(con, chat, f"WhatsApp, customer: {said}")
    return line


def _story(con, chat, text):
    shop.note(con, con.execute("SELECT customer_id FROM chats WHERE id = ?", (chat,)).fetchone()[0], "talk", text)


def report(con, meta_id, status):
    if status == "failed":
        with con:
            r = con.execute("UPDATE chat_lines SET status = 'failed' WHERE meta_id = ? AND by != 'customer' RETURNING chat_id", (meta_id,)).fetchone()
            if r:
                con.execute("UPDATE chats SET mode = 'person' WHERE id = ? AND mode = 'bot'", (r["chat_id"],))


# ---- pick an answer
def answers():
    """[(title, text)] from answers.md, in the words of the owner."""
    parts = re.split(r"^## +", ANSWERS.read_text(encoding="utf-8"), flags=re.M)[1:]
    return [(p.split("\n", 1)[0].strip(), p.split("\n", 1)[1].strip()) for p in parts]


RULES = """You sort WhatsApp messages of a clothing shop. The messages mix English and Hindi, often in English letters.
Below are the only answers that the shop has. Pick the number of the one answer that fully answers the message.
Pick 0 when: no answer fits fully, the message asks two different things, it is an order, a complaint, a question about one special order,
a wish for a discount, or anything that is not about these answers. When you are not sure, pick 0. A person will then help."""


def pick(text, all_):
    """Ask the AI model on this computer for one number. 0 = a person."""
    listed = "\n".join(f"{i}. {t}: {a}" for i, (t, a) in enumerate(all_, 1))
    form = {"type": "object", "required": ["answer"], "properties": {"answer": {"type": "integer", "minimum": 0, "maximum": len(all_)}}}
    r = requests.post(OLLAMA, timeout=120, json={"model": MODEL, "stream": False, "think": False, "format": form, "options": {"temperature": 0, "seed": 7},
                                                 "messages": [{"role": "system", "content": f"{RULES}\n\n{listed}"}, {"role": "user", "content": text[:1000]}]})
    r.raise_for_status()
    n = json.loads(r.json()["message"]["content"])["answer"]
    return n if type(n) is int and 0 <= n <= len(all_) else 0


def trouble(text):
    """A complaint in the owner's list of words? Whole words only."""
    t = " " + " ".join(re.findall(r"\w+", text.lower())) + " "
    return any(f" {w} " in t for w in TROUBLE)


# ---- what to do with one message
def decide(con, chat, text, at, now):
    """Returns (what, words). what = 'answer', 'person', 'stop', 'start' or 'quiet'."""
    word = re.sub(r"[^\w]", "", text or "").lower()
    if word == "stop":
        return ("stop", STOPPED) if chat["mode"] != "stop" else ("quiet", None)
    if word == "start" and chat["mode"] == "stop":
        return "start", HELLO
    if chat["mode"] != "bot":                                  # a person is already here, or the customer said STOP
        return "quiet", None
    if word in ("person", "human", "agent", "insaan", "insan") or text is None or now - at > FRESH or trouble(text):
        return "person", CALLED
    day, month = str(now.date()), str(now.date().replace(day=1))
    if con.execute("SELECT count(*) FROM chat_lines WHERE chat_id = ? AND by = 'bot' AND at >= ?", (chat["id"], day)).fetchone()[0] >= PER_CHAT:
        return "person", CALLED
    if sent_this_month(con, month) >= MONTH_CAP:
        return "person", None                                  # no automatic words any more this month, the owner sees it on the desk
    all_ = answers()
    try:
        n = pick(text, all_)
    except Exception as x:                                     # no AI, no guess
        with con:
            shop.log(con, "whatsapp pick", False, type(x).__name__)
        n = 0
    if not n:
        return "person", CALLED
    title, words = all_[n - 1]
    known = con.execute("SELECT 1 FROM chat_lines WHERE chat_id = ? AND by = 'bot' AND at > ?", (chat["id"], (now - WINDOW).isoformat(timespec="seconds"))).fetchone()
    return title, words if known else f"{words}\n\n{HELLO}"


def sent_this_month(con, month=None):
    month = month or str(datetime.now().date().replace(day=1))
    return con.execute("SELECT count(*) FROM chat_lines WHERE by != 'customer' AND status IN ('sending', 'sent') AND at >= ?", (month,)).fetchone()[0]


def work(con, line, send, now=None):
    """Handle one saved message, exactly once."""
    now = now or datetime.now()
    with con:
        got = con.execute("UPDATE chat_lines SET status = 'working' WHERE id = ? AND status = 'new' RETURNING *", (line,)).fetchone()
    if not got:
        return "already done"
    chat = con.execute("SELECT * FROM chats WHERE id = ?", (got["chat_id"],)).fetchone()
    text = None if got["text"] == NO_TEXT else got["text"]
    what, words = decide(con, chat, text, datetime.fromisoformat(got["at"]), now)
    with con:
        con.execute("BEGIN IMMEDIATE")
        if con.execute("SELECT mode FROM chats WHERE id = ?", (chat["id"],)).fetchone()[0] != chat["mode"]:
            what, words = "quiet", None                        # a person took over while the AI was still thinking
        con.execute("UPDATE chat_lines SET answer = ? WHERE id = ?", (what, line))
        mode = {"person": "person", "stop": "stop", "start": "bot"}.get(what)
        if mode:
            con.execute("UPDATE chats SET mode = ? WHERE id = ?", (mode, chat["id"]))
        if what == "person":
            _enquiry(con, chat, got)
    if words and now - datetime.fromisoformat(got["at"]) < WINDOW:
        say(con, chat["id"], words, "bot", send, what, now)
    with con:
        con.execute("UPDATE chat_lines SET status = 'done' WHERE id = ?", (line,))
    return what


def _enquiry(con, chat, got):
    """For the mini CRM of part 2: a new line in its list, when both parts share one shop.db."""
    if con.execute("SELECT 1 FROM sqlite_master WHERE name = 'enquiries'").fetchone():
        c = con.execute("SELECT * FROM customers WHERE id = ?", (chat["customer_id"],)).fetchone()
        con.execute("INSERT OR IGNORE INTO enquiries (customer_id, name, phone, email, source, message, once, follow_up, created) VALUES (?, ?, ?, ?, 'whatsapp', ?, ?, ?, ?)",
                    (c["id"], c["name"], c["phone"], c["email"], got["text"][:1000], got["meta_id"], got["at"][:10], shop.now()))


def left(chat, now=None):
    """How long a free text is still possible in this chat."""
    if not chat["last_in"]:
        return timedelta(0)
    return max(timedelta(0), datetime.fromisoformat(chat["last_in"]) + WINDOW - (now or datetime.now()))


def say(con, chat_id, words, by, send, answer=None, now=None):
    """Send one text and remember it. Returns '' or the reason why it did not work."""
    chat = con.execute("SELECT * FROM chats WHERE id = ?", (chat_id,)).fetchone()
    if not left(chat, now):
        return "The 24 hours are over. Now only a template that Meta has approved can be sent."
    stamp = (now or datetime.now()).isoformat(timespec="seconds")
    with con:
        n = con.execute("INSERT INTO chat_lines (chat_id, by, text, answer, status, at) VALUES (?, ?, ?, ?, 'sending', ?)", (chat_id, by, words, answer, stamp)).lastrowid
    try:
        meta_id, bad = send({"recipient": chat["user_id"]} if not chat["number"] else {"to": chat["number"]}, words), ""
    except Exception as x:
        meta_id, bad = None, f"not sent ({type(x).__name__})"
    with con:
        con.execute("UPDATE chat_lines SET status = ?, meta_id = ? WHERE id = ?", ("failed" if bad else "sent", meta_id, n))
        shop.log(con, "whatsapp", not bad, bad or f"chat {chat_id}")
        if bad:
            con.execute("UPDATE chats SET mode = 'person' WHERE id = ? AND mode = 'bot'", (chat_id,))
        else:
            _story(con, chat_id, f"WhatsApp, {by}: {words}")
    return bad


def catch_up(con, send):
    """After a restart. What nobody has started is handled now. What was cut in the middle goes to a person:
    the answer may already be out, and nobody should get it twice."""
    with con:
        con.execute("UPDATE chats SET mode = 'person' WHERE mode = 'bot' AND id IN (SELECT chat_id FROM chat_lines WHERE status = 'working')")
        con.execute("UPDATE chat_lines SET status = 'done', answer = 'person' WHERE status = 'working'")
    for r in con.execute("SELECT id FROM chat_lines WHERE by = 'customer' AND status = 'new' ORDER BY id").fetchall():
        work(con, r["id"], send)
