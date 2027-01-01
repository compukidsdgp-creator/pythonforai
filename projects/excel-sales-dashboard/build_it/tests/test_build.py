"""Every step, the checker, and a second calculation with LibreOffice."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest
from openpyxl import load_workbook

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import check_me  # noqa: E402

STEP = {p.stem[4]: p.read_text() for p in (HERE / "steps").glob("step*.py")}


@pytest.fixture
def kit(tmp_path):
    k = tmp_path / "kit"
    shutil.copytree(HERE, k, ignore=shutil.ignore_patterns("tests", "my_dashboard.py", "dashboard.xlsx", "__pycache__"))
    return k


def bits(kit, code):
    (kit / "my_dashboard.py").write_text(code)
    return "".join(str(int(bool(r))) for _, r, _ in check_me.results(kit))


@pytest.mark.parametrize("n,want", [("1", "1100000"), ("2", "1110000"), ("3", "1111000"), ("4", "1111000"), ("5", "1111100"), ("6", "1111110"), ("7", "1111110"), ("8", "1111111")])
def test_steps(kit, n, want):
    assert bits(kit, STEP[n]) == want


def test_no_file(kit):
    assert not any(r for _, r, _ in check_me.results(kit))


@pytest.mark.parametrize("old,new", [
    ('"=SUM(Sales!D:D)"', "4146"), ("Sales!B:B, A{n}", "Sales!C:C, A{n}"), ("start=5", "start=6"), ("Dashboard!B5:B8", "Dashboard!B5:B7"), ('ws.title = "Sales"', 'ws.title = "Sale"'),
    ("wb.save", "# wb.save"), ("D{n}*E{n}", "D{n}+E{n}"), ("map(int, row[3:])", "map(int, row[2:])"), ('"=SUM(Sales!F:F)"', '"=SUM(Sales!F2:F145)"'), ("start=1", "start=0")])
def test_usual_mistakes_are_never_right(kit, old, new):
    (kit / "my_dashboard.py").write_text(STEP["8"].replace(old, new, 1))
    assert old in STEP["8"] and check_me.main(kit) == 1


def test_the_hint_for_text(kit, capsys):
    (kit / "my_dashboard.py").write_text(STEP["4"])
    check_me.main(kit)
    assert "The units are text" in capsys.readouterr().out


@pytest.mark.skipif(not shutil.which("soffice"), reason="needs LibreOffice")
@pytest.mark.parametrize("n,units", [("4", 0), ("7", 4134)])
def test_libreoffice_calculates_the_same(kit, n, units):
    (kit / "my_dashboard.py").write_text(STEP[n])
    subprocess.run([sys.executable, "my_dashboard.py"], cwd=kit, check=True)
    out = tempfile.mkdtemp()
    subprocess.run(["soffice", "--headless", "--convert-to", "xlsx", "--outdir", out, str(kit / "dashboard.xlsx")], check=True, capture_output=True, timeout=180)
    b = load_workbook(Path(out) / "dashboard.xlsx", data_only=True)["Dashboard"]
    assert (b["B1"].value, b["B2"].value, b["B5"].value) == (82370600, units, 23498200)


def test_look_changes_no_formula(kit):
    got = []
    for n in "67":
        (kit / "my_dashboard.py").write_text(STEP[n])
        subprocess.run([sys.executable, "my_dashboard.py"], cwd=kit, check=True)
        wb = load_workbook(kit / "dashboard.xlsx")
        got.append([[c.value for r in ws for c in r] for ws in wb])
    assert got[0] == got[1]


def test_lines():
    assert sum(1 for x in STEP["7"].splitlines() if x.strip()) == 30 and max(map(len, STEP["8"].splitlines())) <= 63


def counter_shop(kit, price="410"):
    (kit / "data/sales.csv").write_text("Date,Region,Product,Units,Price\n" + "\n".join(f"2026-12-0{i},Counter {i % 3 + 1},Rice {i % 2},{i + 2},{price}" for i in range(1, 9)))      # no line break at the end
    return STEP["7"].replace('["North", "South", "East", "West"]', '["Counter 1", "Counter 2", "Counter 3"]').replace("A5:A8", "A5:A7").replace("B5:B8", "B5:B7")


@pytest.mark.parametrize("price", ["410", "410.50"])
def test_your_own_data(kit, price):
    (kit / "my_dashboard.py").write_text(counter_shop(kit, price).replace("map(int", "map(float" if "." in price else "map(int"))
    assert check_me.main(kit) == 0


@pytest.mark.parametrize("old,new", [("=SUM(Sales!D:D)", "=SUM(Sales!D)"), ("=SUM(Sales!F:F)", "=SUM(Sales!F)"), ("Dashboard!B5:B8", "Sales!B5:B8"), ("Sales!F:F, Sales!B:B", "Sales!F, Sales!B:B")])
def test_more_mistakes(kit, old, new):
    assert old in STEP["7"]
    (kit / "my_dashboard.py").write_text(STEP["7"].replace(old, new, 1))
    assert check_me.main(kit) == 1


@pytest.mark.parametrize("old,new", [("=SUMIFS(Sales!F:F, Sales!B:B, A{n})", "=SUMIF(Sales!B:B, A{n}, Sales!F:F)"), ("=SUM(Sales!F:F)", "=B5+B6+B7+B8"), ("=D{n}*E{n}", "=PRODUCT(D{n}:E{n})"), ('"Total sales"', '"Total sales:"')])
def test_other_right_ways(kit, old, new):
    assert old in STEP["7"]
    (kit / "my_dashboard.py").write_text(STEP["7"].replace(old, new, 1))
    assert check_me.main(kit) == 0
