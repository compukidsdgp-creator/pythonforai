"""From an order to an invoice and a receipt. There is no AI in this file: a bill must not guess.
The order is read, never typed again > the kind of bill depends on the shop > tax is counted in paise from the client's own list
> the invoice gets the next number and cannot change any more > money comes in, and every payment gets a receipt."""
import csv
import json
import re
from datetime import date, datetime
from pathlib import Path

import shop
from letters import clean

ITEMS = Path(__file__).with_name("items.csv")
C = shop.CLIENT
ORDER_TABLES = """
CREATE TABLE IF NOT EXISTS quotations (id INTEGER PRIMARY KEY, number TEXT NOT NULL UNIQUE, customer_id INTEGER NOT NULL REFERENCES customers, request TEXT NOT NULL, needed_by TEXT NOT NULL DEFAULT '', warnings TEXT NOT NULL DEFAULT '[]',
  status TEXT NOT NULL DEFAULT 'draft' CHECK (status IN ('draft', 'sent', 'accepted', 'replaced', 'closed')), discount INTEGER NOT NULL DEFAULT 0 CHECK (discount >= 0), delivery INTEGER NOT NULL DEFAULT 0, total INTEGER NOT NULL DEFAULT 0,
  valid_until TEXT, created TEXT NOT NULL, sent TEXT);
CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY, number TEXT NOT NULL UNIQUE, quotation_id INTEGER UNIQUE REFERENCES quotations, customer_id INTEGER NOT NULL REFERENCES customers, status TEXT NOT NULL DEFAULT 'new' CHECK (status IN ('new', 'in work', 'ready', 'delivered', 'cancelled')),
  needed_by TEXT NOT NULL, delivery INTEGER NOT NULL, discount INTEGER NOT NULL, total INTEGER NOT NULL, created TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS order_items (id INTEGER PRIMARY KEY, order_id INTEGER NOT NULL REFERENCES orders, product TEXT NOT NULL, detail TEXT NOT NULL, qty INTEGER NOT NULL, price INTEGER NOT NULL, amount INTEGER NOT NULL);
"""                                                            # the same tables as in part 5, the quotation desk
TABLES = ORDER_TABLES + """
CREATE TABLE IF NOT EXISTS invoices (id INTEGER PRIMARY KEY, number TEXT NOT NULL UNIQUE, order_id INTEGER NOT NULL REFERENCES orders, customer_id INTEGER NOT NULL REFERENCES customers, kind TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'paid', 'cancelled')), seller TEXT NOT NULL, buyer TEXT NOT NULL, address TEXT NOT NULL, state TEXT NOT NULL, gstin TEXT NOT NULL,
  taxable INTEGER NOT NULL, cgst INTEGER NOT NULL, sgst INTEGER NOT NULL, igst INTEGER NOT NULL, total INTEGER NOT NULL, day TEXT NOT NULL, created TEXT NOT NULL, sent TEXT, reason TEXT NOT NULL DEFAULT '');
CREATE UNIQUE INDEX IF NOT EXISTS one_invoice ON invoices (order_id) WHERE status <> 'cancelled';
CREATE TABLE IF NOT EXISTS invoice_lines (id INTEGER PRIMARY KEY, invoice_id INTEGER NOT NULL REFERENCES invoices, product TEXT NOT NULL, detail TEXT NOT NULL, hsn TEXT NOT NULL, qty INTEGER NOT NULL, price INTEGER NOT NULL, discount INTEGER NOT NULL, taxable INTEGER NOT NULL, rate INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS payments (id INTEGER PRIMARY KEY, number TEXT NOT NULL UNIQUE, invoice_id INTEGER NOT NULL REFERENCES invoices, amount INTEGER NOT NULL CHECK (amount > 0), how TEXT NOT NULL, ref TEXT NOT NULL, day TEXT NOT NULL, created TEXT NOT NULL, reason TEXT NOT NULL DEFAULT '');
"""
STATES = {"Jammu and Kashmir": "01", "Himachal Pradesh": "02", "Punjab": "03", "Chandigarh": "04", "Uttarakhand": "05", "Haryana": "06", "Delhi": "07", "Rajasthan": "08", "Uttar Pradesh": "09", "Bihar": "10", "Sikkim": "11",
          "Arunachal Pradesh": "12", "Nagaland": "13", "Manipur": "14", "Mizoram": "15", "Tripura": "16", "Meghalaya": "17", "Assam": "18", "West Bengal": "19", "Jharkhand": "20", "Odisha": "21", "Chhattisgarh": "22",
          "Madhya Pradesh": "23", "Gujarat": "24", "Dadra and Nagar Haveli and Daman and Diu": "26", "Maharashtra": "27", "Karnataka": "29", "Goa": "30", "Lakshadweep": "31", "Kerala": "32", "Tamil Nadu": "33", "Puducherry": "34",
          "Andaman and Nicobar Islands": "35", "Telangana": "36", "Andhra Pradesh": "37", "Ladakh": "38"}
KINDS = {"regular": "TAX INVOICE", "composition": "BILL OF SUPPLY", "no": "BILL"}


def settings_ok():
    """'' or what is missing in client.toml."""
    if no := [k for k in ("shop", "state", "gst") if not C.get(k)]:
        return f"client.toml: {', '.join(no)} is missing."
    if C["gst"] not in KINDS or C["state"] not in STATES:
        return f"client.toml: gst must be {', '.join(KINDS)}, and state the full name of a state."
    return ""


def connect(path=None):
    return shop.connect(TABLES, path)


# ---- money, always whole paise
def paise(x):
    m = re.fullmatch(r"\s*(\d{1,9})(?:\.(\d{1,2}))?\s*", str(x).replace(",", ""))
    if not m:
        raise ValueError(f"“{x}” is not an amount")
    return int(m[1]) * 100 + int((m[2] or "0").ljust(2, "0"))


def money(p):
    """2646000 -> '₹26,460', 49875 -> '₹498.75'"""
    r, rest = divmod(abs(p), 100)
    s = str(r)
    if len(s) > 3:
        s = re.sub(r"(?<=\d)(?=(\d\d)+$)", ",", s[:-3]) + "," + s[-3:]
    return ("-" if p < 0 else "") + "₹" + s + (f".{rest:02d}" if rest else "")


part = lambda amount, rate: (amount * rate + 5000) // 10000    # rate in hundredths of a percent: 5 % = 500. Half a paisa goes up
percent = lambda rate: f"{rate / 100:g}%"

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "- - twenty thirty forty fifty sixty seventy eighty ninety".split()


def words(p):
    """2094750 -> 'Rupees twenty thousand nine hundred forty-seven and fifty paise only'"""
    def say(n):
        if n < 20:
            return ONES[n]
        if n < 100:
            return TENS[n // 10] + ("-" + ONES[n % 10] if n % 10 else "")
        for size, name in ((10_000_000, "crore"), (100_000, "lakh"), (1000, "thousand"), (100, "hundred")):
            if n >= size:
                return f"{say(n // size)} {name}" + (" " + say(n % size) if n % size else "")
    r, rest = divmod(p, 100)
    return f"Rupees {say(r)}" + (f" and {say(rest)} paise" if rest else "") + " only"


# ---- the client's own list of codes and rates
def items():
    """{product: (hsn, rate, above this price in paise, rate above)} from items.csv."""
    out = {}
    bp = lambda x: int(paise(x))                               # '5' -> 500 hundredths of a percent, '2.5' -> 250
    with open(ITEMS, encoding="utf-8-sig", newline="") as f:
        for n, r in enumerate(csv.DictReader(f), 2):
            try:
                above = paise(r["above"]) if (r.get("above") or "").strip() else None
                row = (r["hsn"].strip(), bp(r["rate"]), above, bp(r["rate_above"]) if above is not None else None)
                if not re.fullmatch(r"\d{4}|\d{6}|\d{8}", row[0]) or max(x for x in (row[1], row[3]) if x is not None) > 10000:
                    raise ValueError("the code needs 4, 6 or 8 digits, and a rate is not above 100")
                if r["product"].strip() in out:
                    raise ValueError(f"“{r['product']}” stands there two times")
                out[r["product"].strip()] = row
            except (KeyError, TypeError, ValueError, AttributeError) as x:
                raise ValueError(f"items.csv, line {n}: {x}") from None
    return out


# ---- GST number: a typing mistake is found by its last character
def gstin(x):
    """The clean number, or a ValueError that says what is wrong. '' stays ''. It does not ask the government whether the number is alive."""
    x = re.sub(r"\s", "", x or "").upper()
    if not x:
        return ""
    if not re.fullmatch(r"\d{2}[A-Z]{5}\d{4}[A-Z][1-9A-Z]Z[0-9A-Z]", x):
        raise ValueError("A GST number has 15 characters, for example 19AAAAA0000A1ZZ.")
    if x[:2] not in STATES.values():
        raise ValueError(f"{x[:2]} is not the number of a state.")
    if last(x[:14]) != x[14]:
        raise ValueError("Something in this GST number is typed wrong: the last character does not fit.")
    return x


def last(first14):
    abc, total = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ", 0
    for i, c in enumerate(first14):
        total += sum(divmod(abc.index(c) * (1 + i % 2), 36))
    return abc[-total % 36]


# ---- the calculation
def lines(con, order):
    """The lines of the order, with code, rate and its share of the discount. Prices are read, not calculated again."""
    o = con.execute("SELECT * FROM orders WHERE id = ?", (order,)).fetchone()
    rows = [dict(r) for r in con.execute("SELECT product, detail, qty, price, amount FROM order_items WHERE order_id = ? ORDER BY id", (order,))]
    goods, left = sum(r["amount"] for r in rows), o["discount"]
    if not 0 <= left < goods:
        raise ValueError("The discount is as high as the price or higher. Repair the order first.")
    for r in rows:                                             # the last paisa of the discount goes to the last line
        r["discount"] = left if r is rows[-1] else o["discount"] * r["amount"] // goods
        left -= r["discount"]
    known = items() if C["gst"] != "no" else {}
    for r in rows:
        r["taxable"], r["hsn"], r["rate"] = r["amount"] - r["discount"], "", 0
        if C["gst"] != "no":
            if r["product"] not in known:
                raise ValueError(f"“{r['product']}” has no line in items.csv. Ask your accountant for its code and rate.")
            r["hsn"], r["rate"], above, higher = known[r["product"]]
            if above is not None and r["taxable"] > above * r["qty"]:      # price of one piece, after the discount
                r["rate"] = higher
            if C["gst"] == "composition":
                r["rate"] = 0                                  # this shop pays its tax itself and never shows it to the customer
    if o["delivery"]:                                          # delivery belongs to the goods and takes their rate
        if len({r["rate"] for r in rows}) > 1:
            raise ValueError("Goods with two rates and a delivery charge: ask your accountant how to split the delivery.")
        main = max(rows, key=lambda r: r["taxable"])
        rows.append({"product": "Delivery", "detail": "", "qty": 1, "price": o["delivery"], "amount": o["delivery"], "discount": 0, "taxable": o["delivery"], "hsn": main["hsn"], "rate": main["rate"]})
    return rows


def calc(rows, same):
    """same: do the goods stay in the state of the shop? Every tax is rounded once, and the total is the sum of exactly these printed numbers.
    Never calculate the total in a second way: then it does not fit to the taxes above it. Returns (groups, total)."""
    groups = {}
    for r in rows:
        groups[r["rate"]] = groups.get(r["rate"], 0) + r["taxable"]
    out = []
    for rate, taxable in sorted(groups.items()):
        half = (taxable * rate + 10000) // 20000 if same else 0
        out.append({"rate": rate, "taxable": taxable, "cgst": half, "sgst": half, "igst": 0 if same else part(taxable, rate)})
    return out, sum(g["taxable"] + g["cgst"] + g["sgst"] + g["igst"] for g in out)


def problems(state, address, number, rows, buyer=""):
    """What must be repaired before the invoice is made."""
    if bad := settings_ok():
        return [bad]
    bad = []
    try:
        clean(" ".join([buyer, address, *(r.get("detail", "") for r in rows)]))
    except ValueError as x:
        bad.append(str(x))
    if C["gst"] != "no":
        try:
            if gstin(C.get("gstin")) == "" or C["gstin"][:2] != STATES.get(C["state"]):
                bad.append("client.toml: the GST number of the shop does not fit to its state.")
        except ValueError as x:
            bad.append(f"client.toml, gstin: {x}")
    if C["gst"] != "regular" and state != C["state"]:
        bad.append("Goods to another state normally need a full GST registration. Ask your accountant.")
    try:
        gstin(number)
    except ValueError as x:
        bad.append(str(x))
    if (sum(r["taxable"] for r in rows) >= 5_000_000 or number.strip()) and C["gst"] == "regular" and len(address.strip()) < 10:
        bad.append("The address of the customer is needed: he has a GST number, or the goods cost ₹50,000 or more.")
    return bad


# ---- the invoice: next number, then nothing changes any more
def year(d):
    """The financial year from April to March: 31 March 2027 -> '26-27', 1 April 2027 -> '27-28'"""
    y = d.year - (d.month < 4)
    return f"{y % 100:02d}-{(y + 1) % 100:02d}"


def number(con, table, prefix, d):
    """The next number without a gap. It is taken in the same transaction that saves the invoice: if one fails, both are undone."""
    start = f"{prefix}/{year(d)}/"
    n = max((int(r[0][len(start):]) for r in con.execute(f"SELECT number FROM {table} WHERE substr(number, 1, ?) = ?", (len(start), start))), default=0) + 1
    if len(f"{start}{n:03d}") > 16:
        raise ValueError("An invoice number has at most 16 characters. Take a shorter prefix in client.toml.")
    return f"{start}{n:03d}"


def make(con, order, state, address="", buyer_gstin="", today=None):
    """Makes the invoice of an order. A second click finds the same one. Returns (id, is it new?)."""
    today = today or date.today()
    with con:
        con.execute("BEGIN IMMEDIATE")
        if old := con.execute("SELECT id FROM invoices WHERE order_id = ? AND status <> 'cancelled'", (order,)).fetchone():
            return old[0], False
        o = con.execute("SELECT o.*, c.name FROM orders o JOIN customers c ON c.id = o.customer_id WHERE o.id = ?", (order,)).fetchone()
        if o["status"] == "cancelled":
            raise ValueError("This order is cancelled.")
        rows = lines(con, order)
        if bad := problems(state, address, buyer_gstin, rows, o["name"]):
            raise ValueError(" ".join(bad))
        newest = con.execute("SELECT max(day) FROM invoices").fetchone()[0]
        if newest and newest > str(today):
            raise ValueError(f"There is already an invoice from {newest}. Check the date of this computer.")
        groups, total = calc(rows, state == C["state"])
        seller = json.dumps({k: C.get(k, "") for k in ("shop", "address", "contact", "state", "gstin", "bank")}, ensure_ascii=False)      # a new address tomorrow must not change this invoice
        i = con.execute("INSERT INTO invoices (number, order_id, customer_id, kind, seller, buyer, address, state, gstin, taxable, cgst, sgst, igst, total, day, created) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                        (number(con, "invoices", C.get("prefix", "INV"), today), order, o["customer_id"], C["gst"], seller, o["name"], address.strip(), state, gstin(buyer_gstin),
                         *(sum(g[k] for g in groups) for k in ("taxable", "cgst", "sgst", "igst")), total, str(today), shop.now())).lastrowid
        con.executemany("INSERT INTO invoice_lines (invoice_id, product, detail, hsn, qty, price, discount, taxable, rate) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                        [(i, *(r[k] for k in ("product", "detail", "hsn", "qty", "price", "discount", "taxable", "rate"))) for r in rows])
        shop.note(con, o["customer_id"], "done", f"Invoice for order {o['number']}: {money(total)}")
    return i, True


def get(con, i):
    d = dict(con.execute("SELECT i.*, c.email, o.number AS order_number FROM invoices i JOIN customers c ON c.id = i.customer_id JOIN orders o ON o.id = i.order_id WHERE i.id = ?", (i,)).fetchone())
    d["rows"] = [dict(r) for r in con.execute("SELECT * FROM invoice_lines WHERE invoice_id = ? ORDER BY id", (i,))]
    d["groups"], d["seller"] = {}, json.loads(d["seller"])
    for r in d["rows"]:
        d["groups"][r["rate"]] = d["groups"].get(r["rate"], 0) + r["taxable"]
    d["payments"] = [dict(r) for r in con.execute("SELECT * FROM payments WHERE invoice_id = ? ORDER BY id", (i,))]
    d["paid"] = sum(p["amount"] for p in d["payments"] if not p["reason"])
    d["rest"] = d["total"] - d["paid"]
    return d


def cancel(con, i, reason):
    """A wrong invoice is never deleted: a missing number raises questions. It stays, with a reason, and the order can get a new one."""
    if len(reason.strip()) < 5:
        raise ValueError("Write down why.")
    with con:
        con.execute("BEGIN IMMEDIATE")
        if con.execute("SELECT 1 FROM payments WHERE invoice_id = ? AND reason = ''", (i,)).fetchone() or con.execute("SELECT sent FROM invoices WHERE id = ?", (i,)).fetchone()[0]:
            raise ValueError("The customer already has this invoice, or money has come in. Ask your accountant about a credit note.")
        if not con.execute("UPDATE invoices SET status = 'cancelled', reason = ? WHERE id = ? AND status = 'open'", (reason.strip(), i)).rowcount:
            raise ValueError("This invoice cannot be cancelled.")


# ---- money comes in
def pay(con, i, amount, how, ref="", today=None):
    """Writes down a payment and gives it a receipt number. Never more than the open rest."""
    today = today or date.today()
    with con:
        con.execute("BEGIN IMMEDIATE")
        d = con.execute("SELECT * FROM invoices WHERE id = ?", (i,)).fetchone()
        rest = d["total"] - con.execute("SELECT coalesce(sum(amount), 0) FROM payments WHERE invoice_id = ? AND reason = ''", (i,)).fetchone()[0]
        if d["status"] != "open":
            raise ValueError("This invoice is not open.")
        if not 0 < amount <= rest:
            raise ValueError(f"Only {money(rest)} is open.")
        if ref.strip() and con.execute("SELECT 1 FROM payments WHERE ref = ? AND reason = ''", (ref.strip(),)).fetchone():
            raise ValueError(f"The payment {ref.strip()} is already written down.")
        p = con.execute("INSERT INTO payments (number, invoice_id, amount, how, ref, day, created) VALUES (?, ?, ?, ?, ?, ?, ?)", (number(con, "payments", C.get("receipt_prefix", "REC"), today), i, amount, how, ref.strip(), str(today), shop.now())).lastrowid
        if amount == rest:
            con.execute("UPDATE invoices SET status = 'paid' WHERE id = ?", (i,))
        shop.note(con, d["customer_id"], "done", f"{money(amount)} came in for {d['number']}")
    return p


def unpay(con, p, reason):
    """A payment was typed wrong. The receipt number stays in the list, with the reason, and the invoice is open again."""
    if len(reason.strip()) < 5:
        raise ValueError("Write down why.")
    with con:
        con.execute("BEGIN IMMEDIATE")
        if con.execute("UPDATE payments SET reason = ? WHERE id = ? AND reason = ''", (reason.strip(), p)).rowcount:
            con.execute("UPDATE invoices SET status = 'open' WHERE status = 'paid' AND id = (SELECT invoice_id FROM payments WHERE id = ?)", (p,))


def send(con, i, pdf, name, subject, body, mail):
    """Mails a PDF. The invoice exists already: if the mail fails, only the mail is repeated. Returns '' or the reason."""
    d = get(con, i)
    if not d["email"]:
        return "This customer has no email address."
    try:
        mail(d["email"], subject, body, name.replace("/", "-") + ".pdf", pdf)
    except Exception as x:
        with con:
            shop.log(con, "invoice", False, f"{d['number']} {type(x).__name__}")
        return f"Not sent ({type(x).__name__}). Look into the folder Sent of your mailbox before you try again."
    with con:
        if name == d["number"]:
            con.execute("UPDATE invoices SET sent = ? WHERE id = ?", (shop.now(), i))
        shop.log(con, "invoice", True, name)
    return ""


def letter(d):
    return f"Invoice {d['number']} from {shop.SHOP}", f"Hello {d['buyer'].split()[0]},\n\nthank you for your order. Our invoice {d['number']} over {money(d['total'])} is attached.\n{C.get('bank', '')}\n\n{C.get('sign', shop.SHOP)}"


def month_csv(con, month):
    """Every invoice of one month ('2026-12') for the accountant, also the cancelled ones."""
    out = ["number,date,kind,status,buyer,gstin,state,taxable,cgst,sgst,igst,total,paid,taxable by HSN and rate,reason"]
    r = lambda p: f"{p // 100}.{p % 100:02d}"
    safe = lambda t: '"' + ("'" if t.startswith(("=", "+", "-", "@")) else "") + t.replace('"', '""') + '"'      # Excel must not read a name as a formula
    for x in con.execute("SELECT i.*, (SELECT coalesce(sum(amount), 0) FROM payments WHERE invoice_id = i.id AND reason = '') AS paid, (SELECT group_concat(hsn || ' at ' || (rate / 100.0) || '%: ' || printf('%.2f', t / 100.0), '; ') FROM (SELECT hsn, rate, sum(taxable) AS t FROM invoice_lines WHERE invoice_id = i.id GROUP BY hsn, rate)) AS parts FROM invoices i WHERE substr(day, 1, 7) = ? ORDER BY id", (month,)):
        out.append(",".join([x["number"], x["day"], x["kind"], x["status"], safe(x["buyer"]), x["gstin"], x["state"], *(r(x[k]) for k in ("taxable", "cgst", "sgst", "igst", "total", "paid")), safe(x["parts"] if x["kind"] == "regular" else ""), safe(x["reason"])]))
    return "\ufeff" + "\n".join(out) + "\n"


def waiting(con):
    """Orders without an invoice."""
    return con.execute("""SELECT o.*, c.name, (SELECT group_concat(qty || ' × ' || product, ', ') FROM (SELECT product, sum(qty) qty FROM order_items WHERE order_id = o.id GROUP BY product)) AS what FROM orders o JOIN customers c ON c.id = o.customer_id
                          WHERE o.status <> 'cancelled' AND NOT EXISTS (SELECT 1 FROM invoices i WHERE i.order_id = o.id AND i.status <> 'cancelled') ORDER BY o.id""").fetchall()


day = lambda d: f"{datetime.fromisoformat(d):%d %B %Y}"
