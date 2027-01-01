"""Every step, the checker, the practice phone and the plan for the morning."""
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from openpyxl import load_workbook

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import check_me  # noqa: E402
import every_morning  # noqa: E402

STEP = {p.stem[4]: p.read_text() for p in (HERE / "steps").glob("step*.py")}


@pytest.fixture
def kit(tmp_path):
    k = tmp_path / "kit"
    shutil.copytree(HERE, k, ignore=shutil.ignore_patterns("tests", "my_report.py", "report.xlsx", "__pycache__"))
    return k


def bits(kit, code, seed=1):
    (kit / "my_report.py").write_text(code)
    return "".join(str(int(bool(r))) for _, r, _ in check_me.results(kit, seed))


@pytest.mark.parametrize("n,want", [("1", "1000000"), ("2", "0000000"), ("3", "1110000"), ("4", "1111100"), ("5", "1111110"), ("6", "1111111")])
@pytest.mark.parametrize("seed", [1, 2, 3])
def test_steps(kit, n, want, seed):
    assert bits(kit, STEP[n], seed) == want


def test_no_file(kit):
    assert not any(r for _, r, _ in check_me.results(kit))


def start(kit, code):
    (kit / "my_report.py").write_text(code)
    return subprocess.run([sys.executable, "my_report.py"], cwd=kit, capture_output=True, text=True)


def test_what_the_video_shows(kit):
    assert "All days: 100,380 rupees" in start(kit, STEP["1"]).stdout
    assert "02 November: 7,830 rupees" in start(kit, STEP["2"]).stdout
    assert "11 February: 7,830 rupees" in start(kit, STEP["3"]).stdout
    for _ in range(2):                                                       # the second time changes nothing
        subprocess.run([sys.executable, "add_sales.py"], cwd=kit, check=True)
    r = start(kit, STEP["2"])                                                # day 13: the program stops
    assert r.returncode and "13/02/2027" in r.stderr
    assert "13 February: 11,810 rupees" in start(kit, STEP["3"]).stdout


def test_hint_for_the_date(kit, capsys):
    (kit / "my_report.py").write_text(STEP["2"])
    assert check_me.main(kit) == 1 and 'format="%d/%m/%Y"' in capsys.readouterr().out


@pytest.mark.parametrize("old,new", [
    ('== last', '== sales["Date"].min()'), (".tail(7)", ""), (".tail(7)", ".tail(6)"), ("today.groupby", "sales.groupby"), ('today["Money"].sum()', 'sales["Money"].sum()'), ('* sales["Price"]', '+ sales["Price"]'),
    ('send("report.xlsx", text)', ""), ('send("report.xlsx", text)', 'send("report.xlsx", "hello")'), ("%d/%m/%Y", "%m/%d/%Y"), ("{total:,}", "7,830"), ('.max()', '.iloc[-1]'), ('today.groupby("Product")["Money"].sum()', 'today.groupby("Product")["Money"].max()')])
def test_usual_mistakes_are_never_right(kit, old, new):
    assert old in STEP["6"]
    assert "0" in bits(kit, STEP["6"].replace(old, new, 1))[:6]


@pytest.mark.parametrize("change", [
    lambda s: s.replace('format="%d/%m/%Y"', "dayfirst=True"), lambda s: s.replace("{total:,}", "{total}"), lambda s: s.replace("%d %B", "%d/%m/%Y"), lambda s: s.replace("today", "newest").replace("total", "money"),
    lambda s: s.replace('pd.read_csv("sales.csv")', 'pd.read_csv("sales.csv", parse_dates=["Date"], dayfirst=True)').replace(', format="%d/%m/%Y"', "")])
def test_other_right_ways(kit, change):
    assert bits(kit, change(STEP["6"])) == "1111111"


def test_most_units_is_not_the_best(kit):
    for seed in range(6):
        assert bits(kit, STEP["6"].replace("products.idxmax()", """today.groupby('Product')['Units'].sum().idxmax()"""), seed) == "1111110"


def test_best_and_weakest(kit):
    assert bits(kit, STEP["6"].replace("{products.idxmax()}", "{products.idxmax()}, weakest: {products.idxmin()}")) == "1111111"


def test_the_report(kit):
    start(kit, STEP["4"])
    s = load_workbook(kit / "report.xlsx").active
    assert s["B2"].value == 7830 and len(s._charts) == 1 and not any(str(c.value).startswith("=") for r in s for c in r)


def test_plan_for_windows():
    p = every_morning.plan("07:13")
    assert "'07:13'" in p and "StartWhenAvailable" in p and "AllowStartIfOnBatteries" in p and "my_report.py" in p


@pytest.mark.parametrize("word", ["", "7", "25:00", "07:61", "morning"])
def test_wrong_time(word):
    assert "07:13" in str(every_morning.main(word))


@pytest.mark.skipif(sys.platform != "win32" and not os.environ.get("DISPLAY"), reason="needs a screen")
def test_practice_phone(kit):
    start(kit, STEP["4"])
    assert subprocess.run([sys.executable, "practice_phone.py", "report.xlsx", "11 February: 7,830 rupees"], cwd=kit, env={**os.environ, "PHONE_SECONDS": "2"}, timeout=40).returncode == 0


def test_lines():
    assert sum(1 for x in STEP["5"].splitlines() if x.strip()) == 15 and max(map(len, STEP["6"].splitlines())) <= 70


def test_the_token_is_never_uploaded():
    assert not (HERE / "bot.txt").exists() and "bot.txt" in (HERE / ".gitignore").read_text()
