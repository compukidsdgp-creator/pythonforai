# Excel Sales Dashboard, made by Python

**The lesson of the video is in [build_it](build_it): you type `my_dashboard.py` yourself, 30 lines in seven steps.**

```
python my_dashboard.py    # 144 raw sales become dashboard.xlsx, with living formulas and a chart
python check_me.py        # 7 checks: it adds two sales to a copy and counts every formula again
```

You need Python 3.9 or newer, `pip install -r build_it/requirements.txt`, and Excel, Excel for the web or LibreOffice.

## The older workbook: months, cards and two charts
The workbook from the Python for AI video: 144 rows of sales → Revenue and Month columns → an Excel table `Sales` →
SUMIFS summaries by region and month → KPI cards (SUM, XLOOKUP with MAX) → column and line charts on a clean dashboard.

## Use it
- **Just the file:** run `python build_dashboard.py` (or download the `sales_dashboard` artifact from the latest Actions run) and open `sales_dashboard.xlsx` in Excel.
- **Your own data:** replace `data/sales.csv` (same columns: Date, Region, Product, Units, Price) and build again.
- Works in Excel 2021, Microsoft 365 and the free Excel for the web. XLOOKUP needs one of those; older Excel shows #NAME? in the Top region card.

## Tests
`pytest -q` builds the workbook, recalculates it with LibreOffice and checks every total against Python.
The GitHub Action does the same on every push; add `BOT_TOKEN` and `CHAT_ID` secrets to get a Telegram message.

Data is synthetic, made for teaching.
