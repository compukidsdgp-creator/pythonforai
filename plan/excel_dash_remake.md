# excel_dash, version 2 (plan, 1 January 2027, 9 PM)
The old video only talks over drawn pictures. Nobody types anything, and no real screen is seen.

**Honest problem first:** our rented Windows computer has no Microsoft Excel (it needs a licence and a login), so Excel itself cannot be filmed there. Never show another program and call it Excel.
**Way out that fits a Python channel:** the student types a Python file, and it builds the Excel dashboard with live formulas. On film the finished file opens in LibreOffice Calc (free), and a label says so. The same file opens in Excel, because it is a normal .xlsx. The student uses what he has: Excel, Excel for the web, or LibreOffice.

**Steps, about 16 lines, empty file `my_dashboard.py`:**
1. Read `data/sales.csv`, write it into a sheet, open it: raw rows (first win, before 1:20).
2. The Revenue column as a formula, not as a number.
3. SUMIFS for each region.
4. A chart next to it.
5. The mistake: ranges of different length in SUMIFS, a real #VALUE!. Repair it.
6. Change one sale in the sheet, and the total and the chart move. This is the visible moment and the run of the flow map.
Flow map: sales.csv > my_dashboard.py > Sales sheet > SUMIFS > chart > you.
Challenge: total for each product. check_me.py recalculates with its own code (no LibreOffice needed) and compares.

**Check before the script:** does LibreOffice on the Windows runner show #VALUE! for unequal SUMIFS ranges (Excel does; LibreOffice may say Err:502)? If not, say both. XLOOKUP needs LibreOffice 24.8 or newer. Title: keep the words Excel Sales Dashboard, add Python; then change it in all four title files.
**Same way as free_website:** kit and tests, film_excel_dash.py, make_excel_dash.py, listing of the code during every pause, reels at least 25 s with a first line of at most 2.9 s, independent reviewer, render.
