"""Runs every morning on GitHub Actions: sheet → numbers → Excel file → Telegram."""
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import requests

from report import make_excel, message
from sales import ReportError, clean, numbers, read_sheet

SAMPLE = Path(__file__).with_name("data") / "sales.csv"


def send_file(token, chat_id, path, text):
    try:
        with open(path, "rb") as f:
            return requests.post(f"https://api.telegram.org/bot{token}/sendDocument",
                                 data={"chat_id": chat_id, "caption": text}, files={"document": f}, timeout=60).ok
    except requests.RequestException:       # the error text would contain the bot token, so return False instead
        return False


def main():
    url = os.environ.get("SHEET_URL")
    try:
        df, bad_rows = clean(read_sheet(url) if url else pd.read_csv(SAMPLE, dtype=str))
    except ReportError as e:
        return str(e)
    if df.empty:
        return "There are no complete rows in the sheet yet."
    today = datetime.now(ZoneInfo("Asia/Kolkata")).date()       # GitHub's own clock is UTC
    if not url:
        today = df["Date"].max().date() + timedelta(days=1)     # the sample data has old dates
    n = numbers(df, today)
    path, text = make_excel(n, df), message(n, bad_rows)
    if "--dry-run" in sys.argv:
        print(text)
        return None
    if not send_file(os.environ.get("BOT_TOKEN", ""), os.environ.get("CHAT_ID", ""), path, text):
        return "Telegram did not accept the file. Check BOT_TOKEN and CHAT_ID in GitHub Secrets."
    print("Report sent.")                   # no sales numbers in the log
    return None


if __name__ == "__main__":
    sys.exit(main())
