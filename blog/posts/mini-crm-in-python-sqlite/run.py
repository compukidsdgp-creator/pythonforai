# One rule in the database: no open deal without a next step and a day.
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("""CREATE TABLE deals (
    who TEXT, what TEXT, stage TEXT, next_step TEXT, next_on TEXT,
    CHECK (stage IN ('won', 'lost') OR (next_step IS NOT NULL AND next_on IS NOT NULL)))""")

rows = [
    ("Asha", "5 kurta", "price", "Ask if the price is fine", "2026-12-27"),
    ("Neha", "sherwani", "price", None, None),              # nobody wrote a day
    ("Kabir", "20 aprons", "won", None, None),              # sold, so no next step
    ("Ravi", "40 T-shirts", "price", "Show the sample", "2026-12-29"),
]
for row in rows:
    try:
        db.execute("INSERT INTO deals VALUES (?, ?, ?, ?, ?)", row)
        print("saved     ", row[0])
    except sqlite3.IntegrityError:
        print("NOT saved ", row[0], "- what is the next step, and on which day?")

today = "2026-12-29"
print("\nTo do today:")
for who, step, day in db.execute("SELECT who, next_step, next_on FROM deals WHERE next_on <= ? ORDER BY next_on", (today,)):
    print(" ", who, "-", step, "(late)" if day < today else "")
