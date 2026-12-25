import csv
from collections import defaultdict
from datetime import date
from pathlib import Path

import pytest
from openpyxl import load_workbook

from build_dashboard import MONTHS, REGIONS, build
from recalc import recalc

ROOT = Path(__file__).resolve().parent.parent
ROWS = list(csv.DictReader(open(ROOT / "data" / "sales.csv", newline="", encoding="utf-8")))


@pytest.fixture(scope="module")
def books(tmp_path_factory):
    out = build(out=tmp_path_factory.mktemp("b") / "d.xlsx")
    return load_workbook(out), load_workbook(recalc(out), data_only=True)


def expected():
    reg, mon = defaultdict(int), defaultdict(int)
    for r in ROWS:
        rev = int(r["Units"]) * int(r["Price"])
        reg[r["Region"]] += rev
        mon[MONTHS[date.fromisoformat(r["Date"]).month - 1]] += rev
    return reg, mon


def test_data_has_no_blank_rows():
    assert len(ROWS) == 144 and all(all(v.strip() for v in r.values()) for r in ROWS)


def test_summary_matches_python(books):
    _, v = books
    reg, mon = expected()
    s = v["Summary"]
    for i, name in enumerate(REGIONS, start=2):
        assert s[f"B{i}"].value == reg[name]
    for i, m in enumerate(MONTHS, start=2):
        assert s[f"E{i}"].value == mon[m]


def test_kpis(books):
    f, v = books
    assert v["Dashboard"]["B5"].value == sum(int(r["Units"]) * int(r["Price"]) for r in ROWS)
    assert v["Dashboard"]["E5"].value == sum(int(r["Units"]) for r in ROWS)
    # XLOOKUP is evaluated by Excel, not LibreOffice: check the formula and the answer it must give
    assert f["Dashboard"]["H5"].value.startswith("=_xlfn.XLOOKUP(MAX(Summary!B2:B5)")
    reg, _ = expected()
    assert max(reg, key=reg.get) == "North"


def test_everything_is_a_formula(books):
    f, _ = books
    assert f["Data"]["F2"].value == "=D2*E2"
    assert all(str(f["Summary"][f"B{i}"].value).startswith("=SUMIFS(") for i in range(2, 6))
