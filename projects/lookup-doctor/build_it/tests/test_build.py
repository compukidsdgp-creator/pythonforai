"""The kit as a student uses it, usual mistakes, and other right ways."""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import check_me  # noqa: E402

FIND, WARN = [(HERE / "steps" / n).read_text() for n in ("step6a_find.py", "step6b_warn.py")]
V, IM, X = "=VLOOKUP(A{r},Prices!A:E,5,FALSE)", "=INDEX(Prices!E:E,MATCH(A{r},Prices!A:A,0))", '=_xlfn.XLOOKUP(A{r},Prices!A:A,Prices!E:E,"Not found")'
LAST = '=_xlfn.XLOOKUP("K107",B:B,C:C,"Not found",0,-1)'


@pytest.fixture
def kit(tmp_path):
    k = tmp_path / "kit"
    shutil.copytree(HERE, k, ignore=shutil.ignore_patterns("tests", "my_doctor.py", "__pycache__"))
    return k


def fill(kit, v=V, im=IM, x=X, new=False, last="", doctor=""):
    b = load_workbook(kit / "shop.xlsx")
    if new:                                                                  # what Excel does when a column is put in: the addresses move, the 5 does not
        b["Prices"].insert_cols(3)
        v, im, x = v.replace("A:E", "A:F").replace("$E$", "$F$"), im.replace("E:E", "F:F").replace("$E$", "$F$"), x.replace("E:E", "F:F").replace("$E$", "$F$")
    for c, f in zip("CDE", (v, im, x)):
        for r in range(2, 7):
            b["Bill"][f"{c}{r}"] = f.format(r=r) if f else None
    if last:
        b["Bought"]["E2"] = last
    b.save(kit / "shop.xlsx")
    if doctor:
        (kit / "my_doctor.py").write_text(doctor)
    return "".join(str(int(ok)) for _, ok, _ in check_me.results(kit))


def test_empty(kit):
    assert "".join(str(int(ok)) for _, ok, _ in check_me.results(kit)) == "0000000"


@pytest.mark.parametrize("k,want", [(dict(im="", x=""), "1000000"), (dict(x=""), "1100000"), ({}, "1110000"), (dict(new=True), "1111000"), (dict(new=True, doctor=FIND), "1111100"), (dict(new=True, doctor=WARN), "1111110"), (dict(new=True, doctor=WARN, last=LAST), "1111111")])
def test_steps(kit, k, want):
    assert fill(kit, **k) == want


@pytest.mark.parametrize("k", [
    dict(v="=VLOOKUP(A{r},Prices!A:E,5)"), dict(v="=VLOOKUP(A{r},Prices!A:E,4,FALSE)"), dict(v="=VLOOKUP(A{r},Prices!A:E,5,TRUE)"), dict(v="260"),
    dict(im="=INDEX(Prices!D:D,MATCH(A{r},Prices!A:A,0))"), dict(im="=INDEX(Prices!E:E,MATCH(A{r},Prices!A:A))"), dict(im="=INDEX(Prices!E:E,MATCH(A2,Prices!A:A,0))"), dict(im="=INDEX(Prices!E2:E13,MATCH(A{r},Prices!A:A,0))"),
    dict(x="=_xlfn.XLOOKUP(A{r},Prices!B:B,Prices!E:E)"), dict(x="=_xlfn.XLOOKUP(A{r},Prices!A:A,Prices!D:D)"), dict(x="=_xlfn.XLOOKUP(A{r},Prices!A,Prices!E)"), dict(x="nonsense")])
def test_usual_mistakes_are_never_right(kit, k):
    assert fill(kit, **k)[:3] != "111"


@pytest.mark.parametrize("k", [
    dict(v="=VLOOKUP(A{r},Prices!$A$2:$E$13,5,0)", im="=INDEX(Prices!$E$2:$E$13,MATCH(A{r},Prices!$A$2:$A$13,0))", x="=_xlfn.XLOOKUP(A{r},Prices!$A$2:$A$13,Prices!$E$2:$E$13)"),
    dict(v="=vlookup($A{r},Prices!A:E,5,FALSE())", x='=_xlfn.XLOOKUP(A{r},Prices!A:A,Prices!E:E,"Nothing, sorry",0)')])
@pytest.mark.parametrize("new", [False, True])
def test_other_right_ways(kit, k, new):
    assert fill(kit, new=new, **k).startswith("1111" if new else "1110")


@pytest.mark.parametrize("old,new", [('"FALSE" not in', '"FALSE" in'), ("VLOOKUP(", "XLOOKUP("), (".upper()", ""), ("file.name, ", ""), ('"office"', '"offices"')])
def test_doctor_mistakes(kit, old, new):
    assert old in WARN and not fill(kit, new=True, doctor=WARN.replace(old, new, 1)).startswith("111111")


def test_first_price_is_not_the_last(kit):
    assert fill(kit, last='=_xlfn.XLOOKUP("K107",B:B,C:C)')[6] == "0" and fill(kit, last="=128")[6] == "0"


def test_numbers_of_the_video(kit):
    (kit / "my_doctor.py").write_text(WARN)
    out = subprocess.run([sys.executable, "my_doctor.py"], cwd=kit, capture_output=True, text=True, check=True).stdout.splitlines()
    assert (len(out), sum("NO FALSE" in x for x in out)) == (23, 3)
    b = load_workbook(kit / "shop.xlsx")
    p = {r[0]: r for r in b["Prices"].iter_rows(min_row=2, values_only=True)}
    bill = [r[:2] for r in b["Bill"].iter_rows(min_row=2, max_row=6, values_only=True)]
    assert [sum(q * p[c][k] for c, q in bill) for k in (4, 3)] == [1567, 1325]


def test_lines():
    assert sum(1 for x in WARN.splitlines() if x.strip()) == 13 and max(map(len, WARN.splitlines())) <= 63


@pytest.mark.parametrize("v", ["=VLOOKUP(TRIM(A{r}),Prices!A:E,5,FALSE)", '=IFERROR(VLOOKUP(A{r},Prices!A:E,5,FALSE),"?")', "=+VLOOKUP(A{r},Prices!A:E,5,0)", "=VLOOKUP(A{r},Prices!A:E,COLUMN(Prices!E:E),FALSE)"])
def test_more_right_ways(kit, v):
    assert fill(kit, v=v)[0] == "1"


@pytest.mark.parametrize("v", ["=VLOOKUP(A{r},Prices!A:E,2,FALSE)", "=VLOOKUP(A2,Prices!A:E,5,FALSE)", "=VLOOKUP(A{r},Bought!B:C,2,FALSE)"])
def test_wrong_vlookup_after_the_new_column(kit, v):
    assert fill(kit, v=v, new=True)[0] == "0"


def test_the_unknown_code_must_go_back(kit):
    b = load_workbook(kit / "shop.xlsx")
    b["Bill"]["A6"] = "K199"
    b.save(kit / "shop.xlsx")
    assert fill(kit, new=True)[:4] == "0000" and "A6" in check_me.results(kit)[1][2]


@pytest.mark.parametrize("f", ['=_xlfn.XLOOKUP("K107",B5:B7,C5:C7)', '=_xlfn.XLOOKUP("2 Feb",A:A,C:C,"",0,-1)', '=_xlfn.XLOOKUP("K107",Prices!A:A,Prices!D:D,"",0,-1)'])
def test_challenge_cannot_be_guessed(kit, f):
    assert fill(kit, last=f)[6] == "0"


def test_chart_sheet(kit):
    b = load_workbook(kit / "office/stock.xlsx")
    c = BarChart()
    c.add_data(Reference(b["Stock"], range_string="Stock!B2:B9"))
    b.create_chartsheet("Chart").add_chart(c)
    b.save(kit / "office/stock.xlsx")
    assert fill(kit, new=True, doctor=WARN)[4:6] == "11"
