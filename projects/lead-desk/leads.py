"""Everything that happens to one enquiry: save it, answer at once, sort it, remember the follow-up."""
import hashlib
import json
import re
import threading
import time
from datetime import date, datetime, timedelta

import requests

import mail
import shop

TABLES = """
CREATE TABLE IF NOT EXISTS enquiries (id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES customers, source TEXT NOT NULL, message TEXT NOT NULL, once TEXT NOT NULL UNIQUE,
  heat TEXT NOT NULL DEFAULT 'new' CHECK (heat IN ('new', 'hot', 'warm', 'cold')), heat_by TEXT, why TEXT, status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'done')),
  follow_up TEXT NOT NULL, created TEXT NOT NULL);
"""
SOURCES = {"website": "Website", "instagram": "Instagram", "whatsapp": "WhatsApp", "google": "Google", "shop": "QR code in the shop"}
PERMISSION = "You may contact me about this enquiry."
DAYS = {"hot": 0, "warm": 2, "cold": 7}                        # follow up after so many days
MODEL, OLLAMA = "qwen3.5:4b", "http://localhost:11434/api/chat"
RULES = """You sort enquiries of a clothing shop. The messages mix English and Hindi.
hot: the person wants to buy soon. There is a date, a number of pieces, or a clear wish to order.
warm: the person is interested and asks about price, size, colour or delivery, but has no date and no clear order.
cold: no wish to buy now. Only looking, a job request, selling something to the shop, or not about clothes.
Give the reason in at most 8 simple English words."""
FORM = {"type": "object", "required": ["heat", "why"], "properties": {"heat": {"type": "string", "enum": ["hot", "warm", "cold"]}, "why": {"type": "string"}}}


def connect(path=None):
    return shop.connect(TABLES, path)


def check(name, tel, email, message, permission):
    """The mistakes in the form, in words for the customer. Empty list = all right."""
    bad = []
    if not re.search(r"\w", name or "") or len(name) > 60:
        bad.append("Please write your name.")
    if (tel or "").strip() and not shop.phone(tel):
        bad.append("The mobile number needs 10 digits.")
    if (email or "").strip() and not shop.email(email):
        bad.append("Please check the email address.")
    if not (tel or "").strip() and not (email or "").strip():
        bad.append("We need a mobile number or an email address to answer you.")
    if not 3 <= len((message or "").strip()) <= 1000:
        bad.append("Please tell us in a few words what you need.")
    if not permission:
        bad.append("Please allow us to contact you about this enquiry.")
    return bad


def save(con, name, tel, email, message, source="website"):
    """Returns (id, is it new?). The same person with the same words on the same day is one enquiry, also after a double click."""
    tel, email, message = shop.phone(tel), shop.email(email), message.strip()
    once = hashlib.sha256(f"{tel}|{email}|{' '.join(message.lower().split())}|{date.today()}".encode()).hexdigest()
    with con:                                                  # everything is saved, or nothing
        con.execute("BEGIN IMMEDIATE")
        if old := con.execute("SELECT id FROM enquiries WHERE once = ?", (once,)).fetchone():
            return old["id"], False
        who = shop.customer(con, name.strip(), tel, email)
        con.execute("INSERT INTO consents (customer_id, purpose, words, given) VALUES (?, 'enquiry', ?, ?)", (who, PERMISSION, shop.now()))
        new = con.execute("INSERT INTO enquiries (customer_id, source, message, once, follow_up, created) VALUES (?, ?, ?, ?, ?, ?)",
                          (who, source if source in SOURCES else "website", message, once, str(date.today()), shop.now())).lastrowid
        shop.note(con, who, "enquiry", message[:200])
    return new, True


def reply_text(name):
    """A fixed text that the owner has approved once. No AI, and nothing that the customer typed except a clean first name."""
    first = re.match(r"[^\W\d_]{1,20}", (name or "").strip())
    return f"""Namaste{' ' + first[0] if first else ''},

thank you for writing to {shop.SHOP}. We have your enquiry.
A person from the shop will contact you by the next working day.

This is an automatic reply. You did not write to us? Then please ignore this mail.

{shop.SHOP}"""


def answer(con, enquiry, **how):
    """The instant reply. Sent once, only to someone who gave an email address."""
    e = con.execute("SELECT e.*, c.name, c.email FROM enquiries e JOIN customers c ON c.id = e.customer_id WHERE e.id = ?", (enquiry,)).fetchone()
    if not e["email"]:
        return "no email"
    today = con.execute("SELECT count(*) FROM messages WHERE customer_id = ? AND channel = 'email' AND created >= ?", (e["customer_id"], str(date.today()))).fetchone()[0]
    if today >= 3:
        return "enough for today"                              # nobody can use the form to flood another person's inbox
    body = reply_text(e["name"])
    with con:
        n = con.execute("INSERT OR IGNORE INTO messages (customer_id, channel, subject, body, status, once, created) VALUES (?, 'email', ?, ?, 'approved', ?, ?)",
                        (e["customer_id"], f"We have your enquiry - {shop.SHOP}", body, f"reply-{enquiry}", shop.now()))
        if not n.rowcount:
            return "already sent"
    try:
        how_sent, error = mail.send(e["email"], f"We have your enquiry - {shop.SHOP}", body, **how), ""
    except Exception as x:                                     # the enquiry is safe, the owner sees the problem on the board
        how_sent, error = "failed", f"{type(x).__name__}"
    with con:
        con.execute("UPDATE messages SET status = ?, sent = ? WHERE id = ?", ("failed" if error else "sent", None if error else shop.now(), n.lastrowid))
        shop.log(con, "instant reply", not error, error or f"enquiry {enquiry}")
    return how_sent


def think(message):
    """Ask the AI model on this computer: hot, warm or cold?"""
    r = requests.post(OLLAMA, timeout=300, json={"model": MODEL, "stream": False, "think": False, "format": FORM, "options": {"temperature": 0, "seed": 7},
                                                 "messages": [{"role": "system", "content": RULES}, {"role": "user", "content": message[:1000]}]})
    r.raise_for_status()
    a = json.loads(r.json()["message"]["content"])
    if a["heat"] not in DAYS:
        raise ValueError("unknown heat")
    return a["heat"], str(a["why"])[:80]


def set_heat(con, enquiry, heat, by, why=""):
    """A person's choice always wins over the AI."""
    e = con.execute("SELECT * FROM enquiries WHERE id = ?", (enquiry,)).fetchone()
    day = datetime.fromisoformat(e["created"]).date() + timedelta(days=DAYS[heat])
    with con:
        done = con.execute("UPDATE enquiries SET heat = ?, heat_by = ?, why = ?, follow_up = ? WHERE id = ? AND (? = 'person' OR heat_by IS NULL OR heat_by != 'person')",
                           (heat, by, why, str(day), enquiry, by)).rowcount
        if done:
            shop.note(con, e["customer_id"], "sorted", f"{heat} ({by})")
    return bool(done)


def sort_waiting(path=None):
    """Sort every enquiry that nobody has sorted yet. Without the AI they simply stay on top of the board as new."""
    con = connect(path)
    n = 0
    for e in con.execute("SELECT id, message FROM enquiries WHERE heat = 'new' AND status = 'open' ORDER BY id").fetchall():
        try:
            heat, why = think(e["message"])
        except Exception as x:
            with con:
                shop.log(con, "sort", False, f"{type(x).__name__}, enquiry {e['id']}")
            break
        n += set_heat(con, e["id"], heat, "ai", why)
    con.close()
    return n


busy = threading.Lock()


def sort_later(path=None):
    """In the background, one at a time, so that no customer has to wait for the AI."""
    path = path or shop.FILE
    def work():
        with busy:
            sort_waiting(path)
    t = threading.Thread(target=work, daemon=True)
    t.start()
    return t


def receive(con, name, tel, email, message, source="website", path=None, **how):
    """The whole way of an enquiry. The order matters: save, reply, and only then think."""
    t = time.perf_counter()
    enquiry, new = save(con, name, tel, email, message, source)
    if not new:
        return enquiry, "already here", 0
    said = answer(con, enquiry, **how)
    took = time.perf_counter() - t
    sort_later(path)
    return enquiry, said, took


def follow_up(con, enquiry, day):
    with con:
        con.execute("UPDATE enquiries SET follow_up = ? WHERE id = ?", (str(day), enquiry))


def done(con, enquiry, what):
    with con:
        e = con.execute("SELECT customer_id FROM enquiries WHERE id = ?", (enquiry,)).fetchone()
        con.execute("UPDATE enquiries SET status = 'done' WHERE id = ?", (enquiry,))
        shop.note(con, e["customer_id"], "done", what)


def board(con, status="open"):
    """New ones first, then hot, warm, cold; inside, the oldest follow-up first."""
    return con.execute("""SELECT e.*, c.name, c.phone, c.email, (SELECT status FROM messages WHERE once = 'reply-' || e.id) AS reply FROM enquiries e JOIN customers c ON c.id = e.customer_id
      WHERE e.status = ? ORDER BY CASE heat WHEN 'new' THEN 0 WHEN 'hot' THEN 1 WHEN 'warm' THEN 2 ELSE 3 END, follow_up, e.id""", (status,)).fetchall()


def due(con, day=None):
    day = str(day or date.today())
    return [e for e in board(con) if e["follow_up"] <= day]


def by_source(con):
    """{source: (enquiries, hot ones)}"""
    return {SOURCES[r["source"]]: (r["n"], r["hot"]) for r in con.execute("SELECT source, count(*) n, sum(heat = 'hot') hot FROM enquiries GROUP BY source ORDER BY n DESC, source")}
