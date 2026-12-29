"""The customers' diary: one card for each person, one next step for each open deal, and the whole story in one place."""
import re
from datetime import date, datetime, timedelta
from decimal import Decimal, InvalidOperation

import shop

# The same table as in part 1 (lead desk), so this part also runs alone.
ENQUIRIES = """
CREATE TABLE IF NOT EXISTS enquiries (id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES customers, name TEXT NOT NULL, phone TEXT, email TEXT, source TEXT NOT NULL, message TEXT NOT NULL, once TEXT NOT NULL UNIQUE,
  heat TEXT NOT NULL DEFAULT 'new' CHECK (heat IN ('new', 'hot', 'warm', 'cold')), heat_by TEXT, why TEXT, status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'done')),
  follow_up TEXT NOT NULL, follow_by TEXT, created TEXT NOT NULL);
"""
TABLES = ENQUIRIES + """
CREATE TABLE IF NOT EXISTS deals (id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES customers, enquiry_id INTEGER UNIQUE REFERENCES enquiries, what TEXT NOT NULL,
  value INTEGER CHECK (value >= 0), stage TEXT NOT NULL CHECK (stage IN ('new', 'talking', 'price', 'won', 'lost')),
  next_step TEXT, next_on TEXT, why TEXT, created TEXT NOT NULL, closed TEXT,
  CHECK (stage IN ('won', 'lost') OR (trim(coalesce(next_step, '')) != '' AND next_on IS NOT NULL)));
CREATE TABLE IF NOT EXISTS moves (id INTEGER PRIMARY KEY, deal_id INTEGER NOT NULL REFERENCES deals, at TEXT NOT NULL, old TEXT, new TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS same_person (customer_id INTEGER PRIMARY KEY REFERENCES customers, main_id INTEGER NOT NULL REFERENCES customers, via INTEGER NOT NULL, at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS not_same (a INTEGER NOT NULL, b INTEGER NOT NULL, PRIMARY KEY (a, b));
"""
STAGES = {"new": "New", "talking": "Talking", "price": "Price given", "won": "Sold", "lost": "Not now"}
OPEN = ("new", "talking", "price")


def connect(path=None):
    return shop.connect(TABLES, path)


# ---- money: whole paise, never a float
def paise(x):
    """'2,450.50' -> 245050. Empty -> None."""
    x = str(x or "").replace(",", "").replace("₹", "").strip()
    if not x:
        return None
    try:
        n = Decimal(x) * 100
    except InvalidOperation:
        raise ValueError("Please write the amount in numbers.") from None
    if not n.is_finite() or n < 0 or n != n.to_integral_value() or n > 10**12:
        raise ValueError("Please check the amount.")
    return int(n)


def rupees(n):
    """24505000 -> '₹2,45,050'"""
    if n is None:
        return "no price yet"
    r, p = divmod(n, 100)
    s = str(r)
    head, tail = s[:-3], s[-3:]
    head = re.sub(r"(?<=\d)(?=(\d\d)+$)", ",", head)
    return "₹" + (head + "," if head else "") + tail + (f".{p:02d}" if p else "")


# ---- one person, one card
def main(con, customer):
    """The first card of this person. Joined cards point to it."""
    r = con.execute("SELECT main_id FROM same_person WHERE customer_id = ?", (customer,)).fetchone()
    return r["main_id"] if r else customer


def cards(con, customer):
    """All cards of this person, the main card first."""
    m = main(con, customer)
    return [m] + [r["customer_id"] for r in con.execute("SELECT customer_id FROM same_person WHERE main_id = ? ORDER BY customer_id", (m,))]


def _said_different(con, a, b):
    """Did a person say that somebody in group a and somebody in group b are two people?"""
    return any(con.execute("SELECT 1 FROM not_same WHERE a = ? AND b = ?", (min(x, y), max(x, y))).fetchone() for x in a for y in b)


def join(con, keep, other):
    """Only a link. Nothing is copied and nothing is deleted, so a mistake can be taken back."""
    with con:
        con.execute("BEGIN IMMEDIATE")                         # read and write in one step, also when two people press Join
        keep, group = main(con, keep), cards(con, other)
        if keep in group:
            return False
        if _said_different(con, cards(con, keep), group):
            raise ValueError("You said that there are two people in this group. Press Ask again there first.")
        con.execute("UPDATE same_person SET main_id = ? WHERE main_id = ?", (keep, group[0]))
        con.execute("INSERT INTO same_person VALUES (?, ?, ?, ?)", (group[0], keep, keep, shop.now()))
    return True


def separate(con, customer):
    """Take a join back. The card leaves with everything that was its own, also the cards that were joined to it before."""
    with con:
        con.execute("BEGIN IMMEDIATE")
        if not con.execute("DELETE FROM same_person WHERE customer_id = ?", (customer,)).rowcount:
            return False
        mine = {customer}
        while more := {r["customer_id"] for r in con.execute("SELECT customer_id, via FROM same_person") if r["via"] in mine} - mine:
            mine |= more
        con.executemany("UPDATE same_person SET main_id = ? WHERE customer_id = ?", [(customer, c) for c in mine - {customer}])
    return True


def maybe_same(con):
    """Pairs of cards with the same phone or the same email. It only asks. A family can share one phone."""
    out, seen = [], set()
    for r in con.execute("""SELECT a.id a, b.id b, a.phone = b.phone AS tel FROM customers a JOIN customers b ON a.id < b.id AND (a.phone = b.phone OR a.email = b.email) ORDER BY a.id, b.id""").fetchall():
        pair = tuple(sorted((main(con, r["a"]), main(con, r["b"]))))
        if pair[0] != pair[1] and pair not in seen:
            seen.add(pair)
            if not _said_different(con, cards(con, pair[0]), cards(con, pair[1])):
                out.append((r["a"], r["b"], "phone number" if r["tel"] else "email"))
    return out


def different(con, a, b):
    with con:
        con.execute("INSERT OR IGNORE INTO not_same VALUES (?, ?)", (min(a, b), max(a, b)))


def ask_again(con, a, b):
    with con:
        con.execute("DELETE FROM not_same WHERE a = ? AND b = ?", (min(a, b), max(a, b)))


# ---- deals
def _short(text, most, what):
    """Say it when a text is too long. Never cut it in silence."""
    text = (text or "").strip()
    if len(text) > most:
        raise ValueError(f"{what}: please use at most {most} letters.")
    return text


def _next(step, on):
    step = _short(step, 120, "Next step")
    if not step or not on:
        raise ValueError("What is the next step, and on which day?")
    return step, str(date.fromisoformat(str(on)))


def _start(con, customer, what, step, on, value=None, enquiry=None):
    n = con.execute("INSERT INTO deals (customer_id, enquiry_id, what, value, stage, next_step, next_on, created) VALUES (?, ?, ?, ?, 'new', ?, ?, ?)",
                    (customer, enquiry, what, value, step, on, shop.now())).lastrowid
    con.execute("INSERT INTO moves (deal_id, at, new) VALUES (?, ?, 'new')", (n, shop.now()))
    if enquiry:
        con.execute("UPDATE enquiries SET status = 'done' WHERE id = ?", (enquiry,))
    return n


def _what(what):
    what = _short(what, 200, "What the customer wants")
    if not what:
        raise ValueError("What does the customer want?")
    return what


def start(con, customer, what, step, on, value=None, enquiry=None):
    (step, on), what = _next(step, on), _what(what)
    with con:
        return _start(con, customer, what, step, on, value, enquiry)


def add(con, name, tel, mail, what, step, on):
    """A customer who called or came to the shop. Card and deal are saved together, or nothing."""
    name = _short(name, 60, "Name")
    if not re.search(r"\w", name):
        raise ValueError("Please write the name.")
    if (tel or "").strip() and not shop.phone(tel):
        raise ValueError("The mobile number needs 10 digits.")
    if (mail or "").strip() and not shop.email(mail):
        raise ValueError("Please check the email address.")
    if not shop.phone(tel) and not shop.email(mail):
        raise ValueError("A mobile number or an email address is needed.")
    (step, on), what = _next(step, on), _what(what)
    with con:
        con.execute("BEGIN IMMEDIATE")
        who = shop.customer(con, name, shop.phone(tel), shop.email(mail))
        shop.note(con, who, "talk", f"Asked for: {what}")
        _start(con, who, what, step, on)
    return who


def talked(con, deal, note, stage, step=None, on=None, value=None, why=""):
    """After every talk: what was said, where the deal stands, and what comes next. All of it is saved, or nothing."""
    if stage not in STAGES:
        raise ValueError("Unknown stage.")
    if stage in OPEN:
        step, on = _next(step, on)
    else:
        step = on = None
    note, why = _short(note, 1000, "What was said"), _short(why, 80, "Why")
    if stage == "lost" and not why:
        raise ValueError("Why not? One word is enough.")
    with con:
        con.execute("BEGIN IMMEDIATE")
        d = con.execute("SELECT * FROM deals WHERE id = ?", (deal,)).fetchone()
        if d["stage"] not in OPEN:
            raise ValueError("This deal is closed.")
        value = d["value"] if value is None else value
        if stage in ("price", "won") and value is None:
            raise ValueError("Please write the price.")
        con.execute("UPDATE deals SET stage = ?, next_step = ?, next_on = ?, value = ?, why = ?, closed = ? WHERE id = ?",
                    (stage, step, on, value, why if stage == "lost" else None, None if stage in OPEN else shop.now(), deal))
        if note:
            shop.note(con, d["customer_id"], "talk", note)
        if stage != d["stage"]:
            con.execute("INSERT INTO moves (deal_id, at, old, new) VALUES (?, ?, ?, ?)", (deal, shop.now(), d["stage"], stage))
            shop.note(con, d["customer_id"], "deal", f"{d['what']}: {STAGES[stage]}" + (f", {rupees(value)}" if stage in ("price", "won") else "") + (f" ({why})" if stage == "lost" else ""))


def open_again(con, deal):
    """Sold or Not now was a mistake, or the customer came back."""
    with con:
        con.execute("BEGIN IMMEDIATE")
        d = con.execute("SELECT * FROM deals WHERE id = ?", (deal,)).fetchone()
        if d["stage"] in OPEN:
            return False
        con.execute("UPDATE deals SET stage = 'talking', next_step = 'Look at this order again', next_on = ?, why = NULL, closed = NULL WHERE id = ?", (str(date.today()), deal))
        con.execute("INSERT INTO moves (deal_id, at, old, new) VALUES (?, ?, ?, 'talking')", (deal, shop.now(), d["stage"]))
        shop.note(con, d["customer_id"], "deal", f"{d['what']}: open again")
    return True


def deals(con, customer=None):
    q = "SELECT d.*, c.name, c.phone, c.email FROM deals d JOIN customers c ON c.id = d.customer_id"
    if customer is None:
        return con.execute(q + " ORDER BY d.next_on IS NULL, d.next_on, d.id").fetchall()
    ids = cards(con, customer)
    return con.execute(f"{q} WHERE d.customer_id IN ({','.join('?' * len(ids))}) ORDER BY d.next_on IS NULL, d.next_on, d.id", ids).fetchall()


def today(con, day=None):
    """What to do today: every open deal whose day has come. The longest waiting first."""
    return con.execute("""SELECT d.*, c.name, c.phone, c.email FROM deals d JOIN customers c ON c.id = d.customer_id
                          WHERE d.stage IN ('new', 'talking', 'price') AND d.next_on <= ? ORDER BY d.next_on, d.value DESC, d.id""", (str(day or date.today()),)).fetchall()


def waiting(con):
    """Enquiries from part 1 that have no deal yet."""
    return con.execute("SELECT * FROM enquiries e WHERE status = 'open' AND NOT EXISTS (SELECT 1 FROM deals WHERE enquiry_id = e.id) ORDER BY id").fetchall()


def answered(con, enquiry):
    """Only a question, no new deal. It leaves the list and stays in the story."""
    with con:
        e = con.execute("SELECT customer_id, message FROM enquiries WHERE id = ?", (enquiry,)).fetchone()
        con.execute("UPDATE enquiries SET status = 'done' WHERE id = ?", (enquiry,))
        shop.note(con, e["customer_id"], "done", f"Answered: {e['message']}")


# ---- the card
def story(con, customer):
    """Everything that ever happened with this person, on all of his cards. The newest first."""
    ids = cards(con, customer)
    q = ",".join("?" * len(ids))
    return con.execute(f"""SELECT at, kind, note FROM (
        SELECT at, kind, note, id FROM activities WHERE customer_id IN ({q}) AND kind != 'enquiry'
        UNION ALL SELECT created, 'enquiry', message, id FROM enquiries WHERE customer_id IN ({q})
        UNION ALL SELECT coalesce(sent, created), 'mail', subject || ' [' || status || ']', id FROM messages WHERE customer_id IN ({q})
        UNION ALL SELECT given, 'permission', words, id FROM consents WHERE customer_id IN ({q}) AND ended IS NULL) ORDER BY at DESC, id DESC""", ids * 4).fetchall()


def find(con, words=""):
    """People, one line for each. Search by name, phone or email."""
    words = words.strip().lower()
    out, tel = {}, shop.phone(words) or re.sub(r"\D", "", words)
    for c in con.execute("SELECT * FROM customers ORDER BY name COLLATE NOCASE, id"):
        if not words or words in c["name"].lower() or words in (c["email"] or "") or (len(tel) >= 4 and tel in (c["phone"] or "")):
            m = main(con, c["id"])
            out.setdefault(m, con.execute("SELECT * FROM customers WHERE id = ?", (m,)).fetchone())
    return list(out.values())


def numbers(con, day=None):
    """Counted by Python and SQLite, never by an AI."""
    day = day or date.today()
    by = {s: (0, 0) for s in STAGES}
    for r in con.execute("SELECT stage, count(*) n, coalesce(sum(value), 0) v FROM deals GROUP BY stage"):
        by[r["stage"]] = (r["n"], r["v"])
    month = con.execute("SELECT count(*) n, coalesce(sum(value), 0) v FROM deals WHERE stage = 'won' AND closed >= ?", (str(day.replace(day=1)),)).fetchone()
    lost = [(r["why"], r["n"]) for r in con.execute("SELECT why, count(*) n FROM deals WHERE stage = 'lost' GROUP BY why ORDER BY n DESC, why")]
    return {"stages": by, "month": (month["n"], month["v"]), "lost": lost, "late": sum(d["next_on"] < str(day) for d in today(con, day))}


def backup(con, folder=None):
    """A safe copy, also while the desk is open. Copying the file by hand can miss the newest lines."""
    import sqlite3
    folder = folder or shop.FILE.with_name("backup")
    folder.mkdir(exist_ok=True)
    f = folder / f"shop-{datetime.now():%Y-%m-%d-%H%M%S}.db"
    to = sqlite3.connect(f)
    with to:
        con.backup(to)
    to.close()
    return f


def in_days(n):
    return date.today() + timedelta(days=n)
