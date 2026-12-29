"""An invented shop week: customers, enquiries, talks and deals, always counted from today.
Run it once for a look around:  python practice.py"""
import sys
from datetime import datetime, timedelta

import crm
import shop

# name, phone, email, source, what they wrote, days ago, [(days ago, what was said, stage, next step, in days, price, why not)]
PEOPLE = [
    ("Asha Sen", "9000000001", None, "instagram", "5 cotton kurta chahiye, 20 February ko shaadi hai", 9, [
        (8, "Wants 5 cotton kurta for a wedding, sizes S to XL", "talking", "Send 3 photos", -6, None, ""),
        (6, "Likes the yellow one. Only pure cotton, please", "price", "Ask if the price is fine", -2, "2,450", "")]),
    ("Asha S", None, "asha@example.com", "website", "Can I get the same kurta in size XXL?", 3, []),
    ("Asha Sen", "9000000001", "asha@example.com", "whatsapp", "Is one day enough to change the size?", 2, []),
    ("Ravi Das", "9000000002", "ravi@example.com", "website", "Need 40 T-shirts with print for college fest", 7, [
        (6, "40 pieces, print on the front only, dark blue", "talking", "Make a sample", -1, None, ""),
        (5, "Sample is ready, he comes to the shop", "price", "Show the sample", 0, "9,200", "")]),
    ("Meera Pal", "9000000003", None, "shop", "Lehenga ki range batao", 12, [(11, "Budget up to 6,000, red or maroon", "talking", "Call when the new stock is in", -4, None, "")]),
    ("Kabir Roy", "9000000004", "kabir@example.com", "google", "20 aprons for our cafe", 14, [
        (13, "20 aprons, black, cafe logo later", "price", "Ask about the order", -8, "3,800", ""), (8, "Agreed, pays on pickup", "won", None, None, "3,600", "")]),
    ("Sunita Devi", "9000000005", None, "whatsapp", "cotton saree ka price kya hai?", 10, [(9, "Found it cheaper in the market", "lost", None, None, None, "price")]),
    ("Rakesh Devi", "9000000005", None, "shop", "2 formal shirt size 42", 4, [(4, "Husband of Sunita, same phone. Comes on Sunday", "talking", "Keep 2 shirts ready", 1, None, "")]),
    ("Joseph Minz", "9000000006", "joseph@example.com", "website", "3 school uniforms, size 30", 6, [
        (5, "Needs them before Monday", "price", "Ask about the order", -3, "1,950", ""), (3, "Took all three", "won", None, None, None, "")]),
    ("Farah Khan", "9000000007", None, "instagram", "Is this dress available in XL?", 5, [(5, "XL comes next week", "talking", "Tell her when XL is here", 2, None, "")]),
    ("Neha Gupta", "9000000008", "neha@example.com", "google", "Wedding on 2 March, need sherwani and 6 pagdi", 8, [
        (7, "Sherwani size 40, pagdi in pink", "price", "Ask about the advance", -5, "14,500", "")]),
    ("Imran Ali", None, "imran@example.com", "website", "Do you give a discount on two sarees?", 3, [(2, "10 percent on two, told him by mail", "price", "Ask for his choice", 0, "3,150", "")]),
    ("Pooja Shaw", "9000000009", None, "instagram", "Yellow kids kurta?", 11, [(10, "For a boy of 4 years", "talking", "Send photos", -7, None, "")]),
    ("Tapan Ghosh", "9000000010", None, "shop", "Woollen shawl for my mother", 9, [(9, "Bought one in the shop", "won", None, None, "850", "")]),
    ("Lata Rao", "9000000011", "lata@example.com", "google", "100 pcs plain dupatta wholesale", 6, [(5, "Wants 60 rupees a piece, we can do 72", "price", "Ask the supplier once more", 0, "7,200", "")]),
    ("Vikram Jha", "9000000012", None, "whatsapp", "black jacket L", 13, [(12, "No size L for a month", "lost", None, None, None, "no stock")]),
    ("Anita Bose", "9000000013", "anita@example.com", "website", "Can you stitch a blouse too?", 2, []),
    ("Dev Nair", "9000000014", None, "google", "Linen or cotton for summer shirts?", 1, []),
]


def fill(con):
    if con.execute("SELECT 1 FROM customers").fetchone():
        raise SystemExit("shop.db already has customers. Practice data only goes into an empty file.")
    clock, real = [None], shop.now
    shop.now = lambda: clock[0].isoformat(timespec="seconds")
    noon = datetime.now().replace(hour=11, minute=0, second=0, microsecond=0)
    try:
        for i, (name, tel, mail, source, message, ago, talks) in enumerate(PEOPLE):
            clock[0] = noon - timedelta(days=ago, minutes=60 - i)
            with con:
                who = shop.customer(con, name, tel, mail)
                con.execute("INSERT INTO consents (customer_id, purpose, words, given) VALUES (?, 'enquiry', 'You may contact me about this enquiry.', ?)", (who, shop.now()))
                e = con.execute("INSERT INTO enquiries (customer_id, name, phone, email, source, message, once, follow_up, created) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                                (who, name, tel, mail, source, message, f"practice-{i}", str(clock[0].date()), shop.now())).lastrowid
                shop.note(con, who, "enquiry", message)
            if talks:
                deal = crm.start(con, who, message, "Call", clock[0].date(), enquiry=e)
            for back, said, stage, step, days, price, why in talks:
                clock[0] = noon - timedelta(days=back) + timedelta(minutes=i)
                crm.talked(con, deal, said, stage, step, None if days is None else crm.in_days(days), crm.paise(price), why)
    finally:
        shop.now = real


if __name__ == "__main__":
    if sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    c = crm.connect()
    fill(c)
    print(f"{len(PEOPLE)} invented enquiries are in {shop.FILE.name}. {len(crm.today(c))} deals are waiting for you today.")
