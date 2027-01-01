# XLOOKUP vs VLOOKUP vs INDEX-MATCH, and your own Lookup Doctor

**The lesson of the video is in [build_it](build_it): you type the three formulas into `shop.xlsx`, break the file with one new column, and write `my_doctor.py`, 13 lines.**

```
python my_doctor.py    # looks through the folder office: 23 VLOOKUPs, 3 without FALSE
python check_me.py     # 7 checks: it calculates your formulas itself and gives your doctor an unknown file
```

You need Excel 2021 or newer, Microsoft 365 or LibreOffice 24.8 or newer, and for the last part Python 3.9 or newer with `pip install -r build_it/requirements.txt`.

## The larger tool and the practice file with all three ways

A practice file with the same lookup done in three ways, and a small Python tool that finds risky VLOOKUPs in your own Excel files.

## Try the practice file (no Python needed)

1. Open `lookup-practice.xlsx`. The shop and its prices are invented. XLOOKUP needs Excel for Microsoft 365, Excel 2021 or newer, Excel for the web, Google Sheets, or LibreOffice 24.8 or newer. It does not exist in Excel 2016 and 2019.
2. Go to the sheet **Bill**. The totals of all three ways are 1,567.
3. In the sheet **Prices**, add a new column between Item and Pack. (If Excel shows a yellow bar, press **Enable Editing** first, or the formulas stay empty.)
4. Look at **Bill** again. VLOOKUP now says 1,325. It reads the buying price, and shows no error. INDEX-MATCH and XLOOKUP still say 1,567.

| | VLOOKUP | INDEX-MATCH | XLOOKUP |
|---|---|---|---|
| A new column inside the table | reads the wrong column | safe | safe |
| Exact value | write FALSE | write 0 | by default |
| Looks to the left | no | yes | yes |
| Your own text when nothing is found | with IFERROR | with IFERROR | built in |
| Last match first | no | not directly | last part = -1 |
| Excel 2016 and 2019 | yes | yes | no |

TRIM removes normal spaces. Data copied from a website can hold another kind of space: use `TRIM(SUBSTITUTE(A2,CHAR(160)," "))`.

VLOOKUP with TRUE is right for slabs in order, such as a discount or a grade.

## Lookup Doctor

You need Python 3.10 or newer.

```
pip install openpyxl
python doctor.py my-file.xlsx
```

It lists every VLOOKUP that counts columns or has no FALSE, and writes the same lookup as INDEX-MATCH and as XLOOKUP. For slabs it also writes the near match. Tables that it cannot read, such as `PriceList` or `Table1[...]`, are listed without new formulas. It only reads your file and never changes it. Check a new formula on two or three rows before you use it everywhere. If the cells that you look up hold `*` or `?`, XLOOKUP needs a 2 in its 5th part.

## How we tested

- `tests/test_doctor.py`: the doctor, on Linux and Windows.
- `tests/calc_run.py`: opens the practice file in LibreOffice Calc, reads the results, adds one new column and reads them again. `tests/calc_run.json` is our run of 29 December 2026 in LibreOffice 26.8. GitHub repeats it after every change.
- We did not run it in Microsoft Excel. Without FALSE, on a list that is not in order, Excel may give a different wrong price than LibreOffice.

Make the practice file again: `python make_workbook.py`

MIT licence. Python for AI, https://pythonforai.in
