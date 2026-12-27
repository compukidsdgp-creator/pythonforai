from datetime import date

import pandas as pd
import pytest
from openpyxl import Workbook, load_workbook

import main
import sales
from report import make_excel, message, rupees
from sales import ReportError, clean, csv_link, numbers, read_sheet


def sheet(*rows):
    return pd.DataFrame(rows, columns=["Date", "Product", "Units", "Price"], dtype=str)


GOOD = sheet(("2027-02-10", "Pen", "10", "20"), ("11/02/2027", "Pen", "5", "20"), ("11-02-2027", "Bag", "1", "₹1,200"))
SAME_DAY = ["11/02/2027", "11-02-27", "11.02.2027", "11 Feb 2027", "11-Feb-2027", "2027-02-11", "11/02/2027 09:30", "2027-02-11 09:30:00"]


def test_google_link_becomes_a_csv_link():
    link = "https://docs.google.com/spreadsheets/d/1AbCdEfGhIjKlMnOpQrStUvWxYz012345/edit?usp=sharing#gid=77"
    assert csv_link(link) == "https://docs.google.com/spreadsheets/d/1AbCdEfGhIjKlMnOpQrStUvWxYz012345/export?format=csv&gid=77"
    published = "https://docs.google.com/spreadsheets/d/e/2PACX-1vAbCdEfGhIjKlMnOpQr/pub?output=csv"
    assert csv_link(published) == published


def test_day_first_dates_and_rupee_signs():
    df, bad = clean(GOOD)
    assert bad == [] and list(df["Date"].dt.date) == [date(2027, 2, 10), date(2027, 2, 11), date(2027, 2, 11)]
    assert list(df["Revenue"]) == [200, 100, 1200]


def test_pandas_alone_reads_our_dates_month_first():
    assert pd.to_datetime(pd.Series(["11/02/2027"]))[0].month == 11     # November! That is why to_date() exists
    assert clean(sheet(("11/02/2027", "Pen", "1", "1")))[0]["Date"].iloc[0].month == 2
    df, bad = clean(sheet(*[(d, "Pen", "1", "1") for d in SAME_DAY]))
    assert bad == [] and set(df["Date"].dt.date) == {date(2027, 2, 11)}


def test_bad_rows_are_skipped_and_named():
    df, bad = clean(sheet(("2027-02-11", "Pen", "ten", "20"), (None, None, None, None), ("2027-02-11", "Pen", "2", "20"), ("", "Bag", "1", "5")))
    assert len(df) == 1 and bad == [2, 5]                       # the row numbers you see in the sheet


def test_numbers_for_yesterday():
    n = numbers(clean(GOOD)[0], date(2027, 2, 12))
    assert (n["total"], n["units"], n["month"], n["change"]) == (1300, 6, 1500, 5.5)
    assert n["products"].index[0] == "Bag" and len(n["week"]) == 7 and n["week"][-1] == (date(2027, 2, 11), 1300)


def test_a_day_without_sales_says_so():
    n = numbers(clean(GOOD)[0], date(2027, 2, 14))
    assert "No sales in the sheet" in message(n) and n["change"] is None


def test_rupees():
    assert [rupees(x) for x in (0, -500, 950, 20800, 125000, 12345678)] == ["₹0", "-₹500", "₹950", "₹20,800", "₹1,25,000", "₹1,23,45,678"]


def test_excel_holds_numbers_and_a_chart(tmp_path):
    df, _ = clean(GOOD)
    ws = load_workbook(make_excel(numbers(df, date(2027, 2, 12)), df, tmp_path / "r.xlsx"), data_only=True)["Report"]
    assert (ws["B5"].value, ws["E5"].value, ws["C15"].value, len(ws._charts)) == (1300, 1500, 1300, 1)


def test_why_we_do_not_write_formulas(tmp_path):
    wb = Workbook()
    wb.active["A1"], wb.active["A2"] = 5, "=A1*2"
    wb.save(tmp_path / "f.xlsx")
    assert load_workbook(tmp_path / "f.xlsx", data_only=True).active["A2"].value is None      # no answer until Excel opens it


def test_errors_never_show_the_link(monkeypatch):
    def boom(url, **k):
        raise sales.requests.ConnectionError(url)
    monkeypatch.setattr(sales.requests, "get", boom)
    with pytest.raises(ReportError) as e:
        read_sheet("https://docs.google.com/spreadsheets/d/SECRETSECRETSECRETSECRET/edit")
    assert "SECRET" not in str(e.value) and e.value.__cause__ is None


def test_a_login_page_gives_a_clear_message(monkeypatch):
    page = type("R", (), {"content": b"<!doctype html>\n<html>Sign in</html>", "raise_for_status": lambda s: None})
    monkeypatch.setattr(sales.requests, "get", lambda *a, **k: page())
    with pytest.raises(ReportError, match="sharing"):
        read_sheet("https://x")


def test_sample_run_sends_the_file(monkeypatch, tmp_path, capsys):
    sent = []
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("SHEET_URL", raising=False)
    monkeypatch.setattr(main.sys, "argv", ["main.py"])
    monkeypatch.setattr(main, "send_file", lambda t, c, p, m: sent.append(m) or True)
    assert main.main() is None and "11 Feb 2027" in sent[0]
    assert "₹" not in capsys.readouterr().out                   # no sales numbers in the log
