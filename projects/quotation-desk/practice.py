"""Five invented requests, to try everything without a mailbox:  python practice.py
The AI reads them, Python looks up the prices, and five drafts lie on the desk. Nothing leaves this computer."""
import requests

import quote
import shop

REQUESTS = [
    ("Joya Sen", "Good morning, we need 60 kurtas for our school function: 20 in M, 25 in L and 15 in XL, all navy blue. We need them before 12 March. What is your best price?"),
    ("Kabir Das", "Bhaiya 12 T-shirt chahiye, 8 white aur 4 black, sab L size. Kab tak mil jayega?"),
    ("Meera Pal", "Hello, please send me a price for 2 dupattas, one red and one green, and 3 cotton kurtas in size S."),
    ("Ravi Ghosh", "Can you make 100 T-shirts with our logo on the front? 50 M, 50 L."),
    ("Lata Mondal", "40 school shirts size 30 and 35 school shirts size 32, by 1 June."),
]


def show(con, q):
    d = quote.get(con, q)
    print(f"\n{d['number']}  {d['name']}")
    for r in d["rows"]:
        print(f"  {r['qty']:>3} × {r['product']:<13} {r['detail']:<22} {quote.money(r['price']):>8} {quote.money(r['amount']):>9}")
    print(f"      delivery {quote.money(d['delivery'])}, total {quote.money(d['total'])}" + (f", needed: {d['needed_by']}" if d["needed_by"] else ""))
    for w in quote.json.loads(d["warnings"]):
        print("  !  " + w)


if __name__ == "__main__":
    con, names = quote.connect(), list(quote.price_list())
    print("The AI reads 5 invented requests. It needs up to a minute for each one.", flush=True)
    for name, text in REQUESTS:
        mail = f"{name.split()[0].lower()}@example.com"
        if con.execute("SELECT 1 FROM quotations WHERE request = ?", (text,)).fetchone():
            continue                                           # practice was started before
        try:
            items, when, bad = quote.check(quote.ask(text, names), text)
        except (requests.RequestException, KeyError, ValueError) as x:
            raise SystemExit(f"\nThe AI does not answer ({type(x).__name__}). Start Ollama, run  ollama pull {quote.MODEL}  and then start this practice again.") from None
        show(con, quote.draft(con, name, mail, None, text, items, when, bad))
    print("\nNow open the desk:  streamlit run desk.py --server.address localhost")
