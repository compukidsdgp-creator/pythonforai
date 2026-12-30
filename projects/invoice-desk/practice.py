"""Four invented orders, to try everything:  python practice.py
They look exactly like the orders that the quotation desk of part 5 makes. If your shop.db already has orders, you do not need this file."""
import invoice
import shop

ORDERS = [
    ("Joya Sen", [("Cotton kurta", "M, navy blue", 20, "420"), ("Cotton kurta", "L, navy blue", 25, "420"), ("Cotton kurta", "XL, navy blue", 15, "420")]),
    ("Kabir Das", [("T-shirt", "L, white", 8, "220"), ("T-shirt", "L, black", 4, "220")]),
    ("Meera Pal", [("Dupatta", "red", 1, "180"), ("Dupatta", "green", 1, "180"), ("Cotton kurta", "S", 3, "490")]),
    ("Ravi Ghosh", [("T-shirt", "M", 50, "199.50"), ("T-shirt", "L", 50, "199.50")]),
]

if __name__ == "__main__":
    con = invoice.connect()
    for n, (name, rows) in enumerate(ORDERS, 1):
        no = f"O-SAMPLE-{n:03d}"
        if con.execute("SELECT 1 FROM orders WHERE number = ?", (no,)).fetchone():
            continue                                           # practice was started before
        with con:
            who = shop.customer(con, name, None, f"{name.split()[0].lower()}@example.com")
            total = sum(q * invoice.paise(p) for _, _, q, p in rows)
            o = con.execute("INSERT INTO orders (number, customer_id, needed_by, delivery, discount, total, created) VALUES (?, ?, '', 0, 0, ?, ?)", (no, who, total, shop.now())).lastrowid
            con.executemany("INSERT INTO order_items (order_id, product, detail, qty, price, amount) VALUES (?, ?, ?, ?, ?, ?)", [(o, a, b, q, invoice.paise(p), q * invoice.paise(p)) for a, b, q, p in rows])
        print(f"{no}  {name:<11} {invoice.money(total):>8}")
    print("\nNow open the desk:  streamlit run desk.py --server.address localhost")
