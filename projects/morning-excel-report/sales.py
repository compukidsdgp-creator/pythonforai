"""Reads the sales list from a Google Sheet (or the sample file) and works out the numbers."""
import io
import re
from datetime import timedelta

import pandas as pd
import requests

COLUMNS = ["Date", "Product", "Units", "Price"]


class ReportError(Exception):
    """A problem that you can fix. The message says how."""


def csv_link(url):
    """The link you copy from Google Sheets → a link that gives the same sheet as CSV."""
    found = re.search(r"/spreadsheets/d/([\w-]{20,})", url)
    if not found:
        return url                                              # already a direct CSV link
    gid = re.search(r"gid=(\d+)", url)
    return f"https://docs.google.com/spreadsheets/d/{found[1]}/export?format=csv&gid={gid[1] if gid else 0}"


def read_sheet(url):
    try:
        r = requests.get(csv_link(url), timeout=30)
        r.raise_for_status()
        sheet = pd.read_csv(io.BytesIO(r.content), dtype=str)
    except (requests.RequestException, ValueError):             # never print the error: it contains your private link
        raise ReportError("The sheet did not open. Share it as: Anyone with the link, Viewer.") from None
    sheet.columns = sheet.columns.str.strip().str.capitalize()
    if not set(COLUMNS) <= set(sheet.columns):
        raise ReportError("The first row must have: Date, Product, Units, Price. If it does, check the sharing setting.")
    return sheet


def to_date(col):
    """11/02/2027, 11-02-27, 11 Feb 2027 and 2027-02-11 are all the 11th of February."""
    text = col.fillna("").str.strip().str.replace(r"[T\s]+\d{1,2}:.*$", "", regex=True)      # drop the time, if any
    text = text.str.replace(r"[-.\s]+", "/", regex=True)
    dates = pd.to_datetime(text, format="%d/%m/%Y", errors="coerce")                         # day first
    for style in ("%Y/%m/%d", "%d/%m/%y", "%d/%b/%Y"):
        dates = dates.fillna(pd.to_datetime(text, format=style, errors="coerce"))
    return dates


def to_number(col):
    return pd.to_numeric(col.fillna("").str.replace(r"[₹,\s]", "", regex=True), errors="coerce")


def clean(sheet):
    """→ (good rows with a Revenue column, row numbers of the bad ones as you see them in the sheet)."""
    sheet = sheet[COLUMNS]
    df = pd.DataFrame({"Date": to_date(sheet["Date"]), "Product": sheet["Product"].fillna("").str.replace(r"[\x00-\x1f]", " ", regex=True).str.strip(),
                       "Units": to_number(sheet["Units"]), "Price": to_number(sheet["Price"])})
    empty = sheet.isna().all(axis=1)
    bad = (df.isna().any(axis=1) | (df["Product"] == "")) & ~empty
    good = df[~bad & ~empty].copy()
    good["Revenue"] = good["Units"] * good["Price"]
    return good, [int(i) + 2 for i in df.index[bad]]            # +2: the header is row 1


def numbers(df, today):
    """Everything the report shows. `today` is a date; the report is about the day before."""
    day = today - timedelta(days=1)
    by_day = df.groupby(df["Date"].dt.date)["Revenue"].sum()
    mine = df[df["Date"].dt.date == day]
    products = mine.groupby("Product")["Revenue"].sum().sort_values(ascending=False)
    total, before = by_day.get(day, 0), by_day.get(day - timedelta(days=1), 0)
    week = [day - timedelta(days=i) for i in range(6, -1, -1)]
    this_month = [d.year == day.year and d.month == day.month and d <= day for d in df["Date"].dt.date]
    return {"day": day, "total": total, "change": (total - before) / before if before else None,
            "units": mine["Units"].sum(), "month": df["Revenue"][this_month].sum(),
            "products": products, "week": [(d, by_day.get(d, 0)) for d in week]}
