"""Ready to use:  python morning.py
Every morning one message on the phone of the shop: who must hear from us today? READ_ME_FIRST.txt says how it starts by itself."""
import sqlite3
from send import send

db = sqlite3.connect("diary.db")
rows = db.execute("SELECT name, step FROM orders WHERE day IS NULL OR day <= date('now', 'localtime')").fetchall()

if rows:
    send(f"{len(rows)} today: " + ", ".join(f"{name} ({step or 'no step!'})" for name, step in rows))
