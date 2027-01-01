# Excel report, every morning, by itself

**The lesson of the video is in [build_it](build_it): you type `my_report.py`, 15 lines, and Windows starts it every day.**

```
python my_report.py                 # reads the sales, makes report.xlsx, sends it to a practice phone (or your Telegram bot)
python add_sales.py                 # two new days for the list, step 3 of the video
python every_morning.py 07:13       # from now on every day at 7:13; "off" in the place of the time stops it
python check_me.py                  # 7 checks with a list of sales that your program has never seen
```

You need Python 3.9 or newer, `pip install -r build_it/requirements.txt`, and Excel or LibreOffice. No account and no key.

## The second version: the laptop stays off, GitHub does the work

Every morning GitHub reads your sales list, makes an Excel report about yesterday and sends the file to your Telegram.
Your laptop can stay off. Free tools only: Python, pandas, openpyxl, GitHub Actions, Google Sheets and your own Telegram bot.

The report has four cards (yesterday, units, this month, top product), a 7-day chart, a product list and a sheet with all the data.

## Try it first (no accounts needed)
1. `pip install -r requirements.txt`
2. `python main.py --dry-run` makes `sales_report.xlsx` from the sample data in `data/sales.csv`. All of it is made up.

## Use your own sheet
1. Make a Google Sheet. The first row must be: `Date, Product, Units, Price`. Write dates as `11/02/2027` (day first) or `2027-02-11`.
   If your sheet shows the month first, change it in **File → Settings → Locale → India**.
2. **Share → Anyone with the link → Viewer**, then copy the link.
3. Telegram: open **@BotFather** → `/newbot` → copy the token. Send your bot any message, then open
   `https://api.telegram.org/bot<TOKEN>/getUpdates` and copy `"chat":{"id": …}`.

## Run it every morning
1. Copy this repo to your own GitHub account. If you fork it, open the **Actions** tab and enable the workflows.
2. **Settings → Secrets and variables → Actions** → add `SHEET_URL`, `BOT_TOKEN` and `CHAT_ID`.
3. **Actions → Morning Excel report → Run workflow** to test it. Without `SHEET_URL` it sends the sample report.

The time is in `.github/workflows/report.yml`. GitHub can start a scheduled run late, can drop one when it is very busy,
and pauses schedules in a public repo after 60 days without activity.

## Keep your data safe
- Anyone who has the sheet's link can read the sheet. So the link is a Secret, and no error message shows it.
- Do not keep customer names, phone numbers or other private details in this sheet.
- The Excel file is never saved in the repo, and the log shows no sales numbers.

## Good to know
- Python writes finished numbers, not formulas. A formula written by openpyxl has no answer until Excel opens the file, so a phone preview may show it empty.
- A row with a missing or strange value is skipped, and the message tells you its row number.
- Telegram bots can send files of up to 50 MB.

## Tests
`pip install pytest`, then `pytest -q`. The tests need no internet.

## Licence
MIT.
