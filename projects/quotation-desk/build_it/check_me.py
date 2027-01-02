"""Is your quotation right?   python check_me.py
It asks your own price, quote and doubts with another price list, so that only real sums count. No AI is needed."""
import sys
import traceback
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = ["The price follows the number of pieces", "Every line has its amount, and the total is right", "20 M and 40 L are 60 pieces: one price for both", "Two products are not mixed", "A number that the customer never wrote is found", "A number that the AI left out is found", "CHALLENGE: below 1,500 rupees the delivery costs 40"]
PRICES = {"kurta": {1: 500, 5: 450, 50: 400}, "scarf": {1: 1600, 10: 1500}}


def load(here):
    """Your my_quote.py with our price list."""
    old = sys.modules.get("prices")
    sys.modules["prices"] = types.SimpleNamespace(PRICES={**PRICES, "t-shirt": {1: 250, 10: 220, 50: 200}})
    m = types.ModuleType("my_quote")
    try:
        import builtins
        show, builtins.print = builtins.print, lambda *a, **k: None            # your own test lines stay quiet
        try:
            exec(compile((here / "my_quote.py").read_text(encoding="utf-8-sig"), str(here / "my_quote.py"), "exec"), m.__dict__)
        finally:
            builtins.print = show
    finally:
        sys.modules.pop("prices", None) if old is None else sys.modules.__setitem__("prices", old)
    return m


def reason():
    kind, e, tb = sys.exc_info()
    line = [x.lineno for x in traceback.extract_tb(tb) if x.filename.endswith("my_quote.py")]
    return f"{kind.__name__}: {e}" + (f"  (line {line[-1]})" if line else "")


def results(here=HERE):
    """[(what, right?, hint)]"""
    here, first = Path(here), "First repair the line above"
    done = []

    def add(ok, hint):
        done.append((NAMES[len(done)], bool(ok), hint))

    def rest(hint):
        return done + [(n, False, hint if i == 0 else first) for i, n in enumerate(NAMES[len(done):])]
    if not (here / "my_quote.py").exists():
        return rest("The file my_quote.py is not in this folder. Is it saved?")
    try:
        m = load(here)
    except SyntaxError as e:
        return rest(f"{type(e).__name__}: {e.msg}  (line {e.lineno})")
    except Exception:
        return rest(reason())
    try:
        if not callable(getattr(m, "price", None)):
            return rest("There is no def price(product, pieces): in it yet")
        try:
            got = [m.price("kurta", n) for n in (1, 4, 5, 49, 50, 300)]
        except UnboundLocalError:
            return rest("No price was found. Is it  if pieces >= start:  ? And inside it: each = rupees")
        add(got == [500, 500, 450, 450, 400, 400], "if pieces >= start: each = rupees, and return each behind the loop" if got[0] == 500 else "The first price is wrong. Is it if pieces >= start?")
        if not callable(getattr(m, "quote", None)):
            return rest("There is no def quote(items): in it yet")
        rows, total = m.quote([("kurta", "M", 4)])
        add(len(rows) == 1 and list(rows[0]) == ["kurta", "M", 4, 500, 2000] and total == 2000, "rows.append([product, size, pieces, each, pieces * each]), and the sum of row[4] is the total")
        rows, total = m.quote([("kurta", "M", 20), ("kurta", "L", 40)])
        add(total == 24000 and [r[3] for r in rows] == [400, 400], "Each size is priced alone. Count the same product together: sum(n for p, s, n in items if p == product)")
        rows, total = m.quote([("kurta", "M", 3), ("scarf", "", 9)])
        add(total == 3 * 500 + 9 * 1600, "Kurtas and scarves are counted together. The if p == product is missing")
        if not callable(getattr(m, "doubts", None)):
            return rest("There is no def doubts(items, message): in it yet")
        fine = [m.doubts([("kurta", "M", 20), ("kurta", "L", 40)], "60 kurte, 20 M aur 40 L"), m.doubts([("kurta", "size 32", 7)], "7 kurte size 32")]
        add(m.doubts([("kurta", "M", 20), ("kurta", "L", 400)], "20 M aur 40 L") and not any(fine), "A right message gives a warning, too. Is the total allowed: and n != total ?" if any(fine) else "for n in read if n not in said")
        lost = m.doubts([("t-shirt", "M", 100), ("t-shirt", "L", 50)], "100 T-shirts, 50 M, 50 L")
        add(lost and len(lost) == 1 and not any(fine), "The customer wrote 50 twice, the table has it once: said.count(n) > read.count(n)" if not lost else "One warning for one number: for n in set(said)")
        small, big = m.quote([("kurta", "M", 2)]), m.quote([("kurta", "M", 3)])
        add(small[1] == 1040 and big[1] == 1500 and len(small[0]) == 2, 'Is the sum below 1500? Then one more row: ["delivery", "", 1, 40, 40]. Exactly 1500 is free')
    except Exception:
        return rest(reason())
    return done


def main(here=HERE):
    print("\n  Checking your quotation.\n")
    done = []
    for what, ok, hint in results(here):
        done.append(bool(ok))
        print(f"  [{'x' if ok else ' '}] {what}" + ("" if ok else f"\n      HINT: {hint}"))
    print(f"\n  {sum(done)} of 7." + (" Your quotation is right." if all(done[:6]) else " Repair the first empty box.") + (" And the challenge, too!" if all(done) else "") + "\n")
    return 0 if all(done[:6]) else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(*sys.argv[1:2]))
