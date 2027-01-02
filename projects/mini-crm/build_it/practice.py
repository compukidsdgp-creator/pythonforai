"""Writes eight invented customers into diary.db, so that your diary is not empty:  python practice.py
The days are counted from today. Your own customers stay. Delete diary.db to start again with an empty diary."""
import sqlite3
from datetime import date, timedelta
from pathlib import Path

FILE = Path(__file__).resolve().parent / "diary.db"
PEOPLE = [("Ravi", "3 cotton sarees", "send photos", -1), ("Meera", "40 T-shirts", "tell the price", 0), ("Kabir", "one jacket", "say that it is here", 0), ("Nisha", "a dress in XL", "ask the tailor", 1),
          ("Tara", "lehenga", "book a visit", 2), ("Imran", "2 shirts", "take the advance", 3), ("Leela", "curtains", "measure the window", 5), ("Joseph", "20 aprons", "send the bill", 7)]


def add(file=FILE, today=None):
    today = today or date.today()
    db = sqlite3.connect(file)
    db.execute("CREATE TABLE IF NOT EXISTS orders (name, what, step, day)")
    have = {x for x, in db.execute("SELECT name || what FROM orders")}
    new = [(n, w, s, str(today + timedelta(d))) for n, w, s, d in PEOPLE if n + w not in have]
    try:
        db.executemany("INSERT INTO orders (name, what, step, day) VALUES (?, ?, ?, ?)", new)
        db.commit()
    except sqlite3.OperationalError:
        raise SystemExit("Your diary.db is from step 1 or 2 and has other columns. Delete diary.db, then run this again.") from None
    db.close()
    return len(new)


if __name__ == "__main__":
    print(add(), "practice customers are in diary.db")
