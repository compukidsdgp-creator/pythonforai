"""The order book, ready to use. An order keeps its own copy of the prices: what you promised stays, also when prices.py changes tomorrow."""
import json
import sqlite3
from datetime import date
from pathlib import Path

FILE = Path(__file__).resolve().parent / "orders.db"
STEPS = ("new", "in work", "ready", "delivered")


def book():
    db = sqlite3.connect(FILE)
    db.execute("CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY, day, name, rows, total, step DEFAULT 'new')")
    return db


def add(name, rows, total):
    db = book()
    with db:
        db.execute("INSERT INTO orders (day, name, rows, total) VALUES (?, ?, ?, ?)", (str(date.today()), name, json.dumps(rows, ensure_ascii=False), total))
    db.close()


def every():
    """[(number, name, what, total, step)], the newest on top"""
    db = book()
    out = [(n, name, ", ".join(f"{r[2]} {r[0]} {r[1]}".strip() for r in json.loads(rows)), total, step) for n, name, rows, total, step in db.execute("SELECT id, name, rows, total, step FROM orders ORDER BY id DESC")]
    db.close()
    return out


def forward(n):
    """new > in work > ready > delivered"""
    db = book()
    with db:
        (step,) = db.execute("SELECT step FROM orders WHERE id = ?", (n,)).fetchone()
        db.execute("UPDATE orders SET step = ? WHERE id = ?", (STEPS[min(STEPS.index(step) + 1, 3)], n))
    db.close()
