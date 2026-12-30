"""The experiment of the video: 10,000 invented orders, once calculated in the way that looks right, once with whole paise.
The usual way: round and print the tax of every line, and calculate the total in a second way, 5 % on everything. Does the printed total fit to the printed numbers?"""
import csv, json, random, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))
import invoice

PRICES = {"Cotton kurta": [(1, 490), (5, 450), (50, 420)], "T-shirt": [(1, 250), (10, 220), (50, 199.50)], "Dupatta": [(1, 180), (10, 165)], "School shirt": [(1, 320), (20, 290)]}      # the list of part 5


def usual(rows):
    """rows: [(qty, price)] with 5 % GST. Returns (sum of the printed lines, printed total)."""
    printed = 0
    for qty, price in rows:
        amount = qty * price
        printed += amount + round(amount * 2.5 / 100, 2) + round(amount * 2.5 / 100, 2)
    return round(printed, 2), round(sum(q * p for q, p in rows) * 1.05, 2)


def ours(rows):
    lines = [{"rate": 500, "taxable": q * invoice.paise(p)} for q, p in rows]
    groups, total = invoice.calc(lines, True)
    return sum(x["taxable"] for x in lines) + sum(g["cgst"] + g["sgst"] for g in groups), total


if __name__ == "__main__":
    rnd, bad, ours_bad = random.Random(7), {}, 0
    for _ in range(10_000):
        rows = []
        for _ in range(rnd.randint(1, 4)):
            steps, qty = PRICES[rnd.choice(list(PRICES))], rnd.randint(1, 60)
            rows.append((qty, [p for n, p in steps if qty >= n][-1]))
        a, b = usual(rows)
        if a != b:
            d = round(abs(a - b) * 100)
            bad[d] = bad.get(d, 0) + 1
        x, y = ours(rows)
        ours_bad += x != y
    out = {"orders": 10_000, "usual_way_does_not_add_up": sum(bad.values()), "by_paise": {str(k): bad[k] for k in sorted(bad)}, "whole_paise_does_not_add_up": ours_bad, "ravi": usual([(50, 199.5), (50, 199.5)]), "ravi_ours": [x / 100 for x in ours([(50, 199.5), (50, 199.5)])]}
    print(json.dumps(out, indent=1))
    (R / "tests/paisa_run.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
