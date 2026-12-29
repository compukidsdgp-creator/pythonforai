import json
import shutil
import subprocess
import sys
from datetime import date, datetime
from pathlib import Path

import pytest
from openpyxl import Workbook, load_workbook

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import desk
import make_claims

C = make_claims.claims()


@pytest.mark.parametrize("typed,want", [("₹1,250", 1250), ("450/-", 450), ("Rs 300", 300), ("Rs. 1,250/-", 1250), ("rs.75.50", 75.5), (90, 90), ("1,00,000", 100000), ("INR 20", 20), ("-500", -500), ("(500)", -500), ("1250 Rs", 1250), ("1,250.50", 1250.5), ("Rs -40", -40), ("1,2,3", None), ("--5", None),
                                        ("about 300", None), ("300+50", None), ("", None), (None, None), (True, None), ("-", None), ("3 x 50", None)])
def test_amounts(typed, want):
    assert desk.amount(typed) == want


@pytest.mark.parametrize("typed,want", [("03/10/2026", date(2026, 10, 3)), ("03-10-26", date(2026, 10, 3)), ("3 Oct 2026", date(2026, 10, 3)), ("3 October 2026", date(2026, 10, 3)), ("03.10.2026", date(2026, 10, 3)),
                                        (datetime(2026, 10, 3), date(2026, 10, 3)), ("31/02/2026", None), ("last week", None), (None, None), ("10/25/2026", None)])
def test_dates_are_day_first(typed, want):
    assert desk.day(typed) == want


def test_practice_sheet_is_untidy_but_readable(tmp_path):
    f = tmp_path / "claims.xlsx"
    make_claims.main(f)
    rows = desk.read(f)
    assert [desk.amount(r[3]) for r in rows] == [c[3] for c in C] and [desk.day(r[0]) for r in rows] == [c[0] for c in C]
    assert len(rows) == 80 and sum(isinstance(r[3], str) for r in rows) > 40 and len({c[2] for c in C}) == 80


def brain(monkeypatch, answer):
    seen = []

    def ask(messages, schema=None, seed=7):
        seen.append(messages)
        return answer(messages[-1]["content"].splitlines())
    monkeypatch.setattr(desk, "ask", ask)
    return seen


def test_the_ai_sees_only_the_notes(monkeypatch, tmp_path):
    f = tmp_path / "claims.xlsx"
    make_claims.main(f)
    before = f.read_bytes()
    seen = brain(monkeypatch, lambda lines: json.dumps({str(i): "Food" for i in range(1, len(lines) + 1)}))
    desk.main(f)
    text = " ".join(m["content"] for s in seen for m in s)
    assert f.read_bytes() == before and len(seen) == 8 and "Asha" not in text and "₹" not in text
    assert (tmp_path / "claims-sorted.xlsx").exists()


@pytest.mark.parametrize("bad", ["not json", "{}", '{"1": "Party"}', '{"1": null}'])
def test_strange_answers_become_check(monkeypatch, bad):
    brain(monkeypatch, lambda lines: bad)
    assert desk.sort_notes(["tea", "cab"]) == ["Check", "Check"]


def test_unreadable_rows_are_marked_and_not_lost(tmp_path):
    f = tmp_path / "x.xlsx"
    bad = desk.write([["01/10/2026", "Asha", "tea", "about 300"], ["last week", "Ravi", "cab", 200], ["02/10/2026", "Ravi", "=1+1", "Rs 50"]], ["Food", "Travel", "Food"], f)
    ws = load_workbook(f)["Clean"]
    assert bad == 2 and [ws.cell(r, 5).value for r in (2, 3, 4)] == ["Check", "Check", "Food"] and ws["D2"].value == "about 300"
    assert ws["C4"].value == "=1+1" and ws["C4"].data_type == "s" and ws.data_validations.dataValidation[0].sqref


def test_missing_heading_is_explained(tmp_path):
    wb = Workbook()
    wb.active.append(["Date", "Name", "Details", "Amount"])
    wb.save(tmp_path / "a.xlsx")
    with pytest.raises(SystemExit, match="note"):
        desk.read(tmp_path / "a.xlsx")


def test_no_ollama_is_explained(monkeypatch, tmp_path):
    make_claims.main(tmp_path / "claims.xlsx")
    monkeypatch.setattr(desk, "OLLAMA", "http://127.0.0.1:9/api/chat")
    with pytest.raises(SystemExit, match="Ollama is not running"):
        desk.main(tmp_path / "claims.xlsx")


@pytest.mark.skipif(not shutil.which("soffice"), reason="needs LibreOffice")
def test_the_sheet_calculates_the_summary(tmp_path):
    f = tmp_path / "c.xlsx"
    desk.write([[d, n, t, a] for d, n, t, a, _ in C], [c[4] for c in C], f)
    subprocess.run(["soffice", "--headless", "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", str(tmp_path / "o"), str(f)], check=True, capture_output=True, timeout=180)
    su = {r[0]: r[1:] for r in load_workbook(tmp_path / "o/c.xlsx", data_only=True)["Summary"].iter_rows(min_row=2, values_only=True)}
    for h in desk.HEADS:
        assert su[h] == (sum(c[3] for c in C if c[4] == h), sum(c[4] == h for c in C))
    assert su["All rows"] == (63914, 80) and su["Not a number"][0] == 0 and su["Same?"] == ("OK", "OK") and su["Check"] == (0, 0)


@pytest.mark.skipif(not shutil.which("soffice"), reason="needs LibreOffice")
def test_an_unreadable_amount_never_says_ok(tmp_path):
    f = tmp_path / "c.xlsx"
    desk.write([["01/10/2026", "Asha", "tea", "about 300"], ["01/10/2026", "Asha", "cab", 100]], ["Food", "Travel"], f)
    subprocess.run(["soffice", "--headless", "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", str(tmp_path / "o"), str(f)], check=True, capture_output=True, timeout=180)
    su = {r[0]: r[1:] for r in load_workbook(tmp_path / "o/c.xlsx", data_only=True)["Summary"].iter_rows(min_row=2, values_only=True)}
    assert su["Not a number"][0] == 1 and su["Same?"][0] == "CHECK"


def sheet(path, *rows):
    wb = Workbook()
    for r in rows:
        wb.active.append(r)
    wb.save(path)
    return path


HEAD = ["Date", "Name", "Note", "Amount"]


def test_total_row_is_left_out(tmp_path):
    f = sheet(tmp_path / "a.xlsx", HEAD, ["01/10/2026", "Asha", "tea", 10], [None, "Total", None, 10], ["02/10/2026", "Ravi", "total station rent", 5])
    assert [r[3] for r in desk.read(f)] == [10, 5]


@pytest.mark.parametrize("rows,words", [((), "headings"), ((HEAD,), "no claims")])
def test_empty_sheets_are_explained(tmp_path, rows, words):
    with pytest.raises(SystemExit, match=words):
        desk.read(sheet(tmp_path / "a.xlsx", *rows))


def test_a_second_run_keeps_the_first_result(monkeypatch, tmp_path):
    f = sheet(tmp_path / "a.xlsx", HEAD, ["01/10/2026", "Asha", "tea", 10])
    brain(monkeypatch, lambda lines: '{"1": "Food"}')
    desk.main(f)
    one = (tmp_path / "a-sorted.xlsx").read_bytes()
    desk.main(f)
    assert (tmp_path / "a-sorted.xlsx").read_bytes() == one and (tmp_path / "a-sorted-2.xlsx").exists()


@pytest.mark.parametrize("error,words", [(desk.requests.HTTPError, "ollama pull"), (desk.requests.Timeout, "too long")])
def test_model_problems_are_explained(monkeypatch, tmp_path, error, words):
    def ask(*a, **k):
        raise error()
    monkeypatch.setattr(desk, "ask", ask)
    with pytest.raises(SystemExit, match=words):
        desk.main(sheet(tmp_path / "a.xlsx", HEAD, ["01/10/2026", "Asha", "tea", 10]))


def test_numbers_of_the_video():
    """The recorded real run: the words of the video must match it."""
    d = json.loads((ROOT / "tests/real_run.json").read_text(encoding="utf-8"))
    assert len(d["heads"]) == 80 and len(d["wrong"]) == sum(h != c[4] for h, c in zip(d["heads"], C))
    one = d["formulas"]
    assert all(x["ok"] or not x["mini_ok"] for x in one[0])          # the 6-row test finds every wrong formula of the first round
