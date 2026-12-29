"""Checks the numbers of a real run in LibreOffice Calc 24.8 or newer. Made by tests/calc_run.py."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
import make_workbook as m

RUN = json.loads((Path(__file__).parent / "calc_run.json").read_text(encoding="utf-8"))
SELL, BUY = {p[0]: p[4] for p in m.PRICES}, {p[0]: p[3] for p in m.PRICES}
WHOLE = {k: sum(q * d[c] for c, q in m.BILL) for k, d in (("sell", SELL), ("buy", BUY))}


def test_before_the_new_column_all_three_agree():
    for row in RUN["before"]["Bill"][1:-1]:
        assert [float(x) for x in row[2:5]] == [SELL[row[0]]] * 3
    assert [float(x) for x in RUN["before"]["Bill"][-1][5:]] == [WHOLE["sell"]] * 3


def test_after_the_new_column_vlookup_silently_uses_the_buying_price():
    for row in RUN["after"]["Bill"][1:-1]:
        assert [float(x) for x in row[2:5]] == [BUY[row[0]], SELL[row[0]], SELL[row[0]]]
    assert [float(x) for x in RUN["after"]["Bill"][-1][5:]] == [WHOLE["buy"], WHOLE["sell"], WHOLE["sell"]]


def test_without_false_salt_costs_as_much_as_rice():
    rows = {r[0]: r[1:] for r in RUN["before"]["Without FALSE"][1:]}
    assert [float(x) for x in rows["K108"]] == [SELL["K103"], SELL["K108"]] == [480, 28]


def test_the_other_answers():
    a = [r[1] for r in RUN["before"]["More"][1:]]
    assert a[:6] == ["K104", "K104", "121", "128", "Not found", "#N/A"]
    assert a[6:10] == ["#N/A", "#N/A", "Not found", str(SELL["K104"])] and float(a[10]) == 0.05
