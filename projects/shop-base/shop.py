"""The shop's memory: one SQLite file, shop.db, for every part of the freelancer series.
Each part only adds its own tables. This file is the same in every project."""
import os
import re
import sqlite3
from datetime import datetime
from pathlib import Path

SHOP = "Demo Kapda Ghar"
FILE = Path(os.environ.get("SHOP_DB", "shop.db"))
BASE = """
CREATE TABLE IF NOT EXISTS customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL, phone TEXT UNIQUE, email TEXT UNIQUE, created TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS consents (id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES customers, purpose TEXT NOT NULL, words TEXT NOT NULL, given TEXT NOT NULL, ended TEXT);
CREATE TABLE IF NOT EXISTS activities (id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES customers, at TEXT NOT NULL, kind TEXT NOT NULL, note TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES customers, channel TEXT NOT NULL, subject TEXT, body TEXT NOT NULL,
  status TEXT NOT NULL CHECK (status IN ('draft', 'approved', 'sent', 'failed')), once TEXT UNIQUE, created TEXT NOT NULL, sent TEXT);
CREATE TABLE IF NOT EXISTS job_log (id INTEGER PRIMARY KEY, at TEXT NOT NULL, job TEXT NOT NULL, ok INTEGER NOT NULL, note TEXT NOT NULL);
"""


def now():
    return datetime.now().isoformat(timespec="seconds")


def connect(more="", path=None):
    """Open the shop's file. more = the extra tables of one part."""
    con = sqlite3.connect(path or FILE, timeout=20, check_same_thread=False)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode = WAL")          # the form and the board can work at the same time
    con.execute("PRAGMA foreign_keys = ON")
    con.executescript(BASE + more)
    return con


def phone(x):
    """'+91 98765-43210' -> '9876543210'. Not an Indian mobile number -> None."""
    n = re.sub(r"[\s().-]", "", str(x or ""))
    m = re.fullmatch(r"(?:\+?91|0)?([6-9]\d{9})", n)
    return m[1] if m else None


def email(x):
    x = str(x or "").strip().lower()
    return x if re.fullmatch(r"[a-z0-9._%+-]{1,64}@[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}", x) and ".." not in x else None


def customer(con, name, tel=None, mail=None):
    """Find the customer by phone or email, or add a new one. Returns the id."""
    row = con.execute("SELECT * FROM customers WHERE phone = ? OR email = ? ORDER BY phone = ? DESC", (tel, mail, tel)).fetchone()
    if not row:
        return con.execute("INSERT INTO customers (name, phone, email, created) VALUES (?, ?, ?, ?)", (name, tel, mail, now())).lastrowid
    for column, value in (("phone", tel), ("email", mail)):
        if value and not row[column] and not con.execute(f"SELECT 1 FROM customers WHERE {column} = ?", (value,)).fetchone():
            con.execute(f"UPDATE customers SET {column} = ? WHERE id = ?", (value, row["id"]))
    return row["id"]


def note(con, customer_id, kind, text):
    """One line in the customer's story."""
    con.execute("INSERT INTO activities (customer_id, at, kind, note) VALUES (?, ?, ?, ?)", (customer_id, now(), kind, text))


def log(con, job, ok, text=""):
    con.execute("INSERT INTO job_log (at, job, ok, note) VALUES (?, ?, ?, ?)", (now(), job, int(ok), str(text)[:300]))
