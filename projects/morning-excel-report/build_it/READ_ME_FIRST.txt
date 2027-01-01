YOUR EXCEL REPORT, EVERY MORNING, BY ITSELF             Python for AI

You type one file, 15 lines. It reads a list of sales, finds the last day, makes an Excel report with a chart, and sends it.
Then your computer starts it every morning.

YOU NEED
  A computer with Windows, Mac or Linux, VS Code, and Python 3.9 or newer.
  A program that opens Excel files: Microsoft Excel, or LibreOffice (free, libreoffice.org). The video shows LibreOffice.
  No account and no key. The report arrives on a practice phone, a window on your computer.

BUILD
  1. Unzip this folder. Double-click start_here.bat (Mac, Linux: sh start_here.sh). It installs pandas, openpyxl and requests.
  2. In VS Code: File, Open Folder, build_it. Make an empty file with the name my_report.py, and follow the video.
  3. Save, then in the terminal:   python my_report.py
  4. Every morning by itself:       python every_morning.py 07:13
     No more:                        python every_morning.py off

  Before step 3, two new days of sales:   python add_sales.py

  Is it right?   python check_me.py     (7 of 7 means that you solved the challenge, too)
  Mac, Linux: python3 in the place of python.
  Stuck?  The finished file of every step is in the folder "steps". Copy its text into my_report.py.

THE FIVE USUAL PROBLEMS
  1. ValueError: time data "13/02/2027" doesn't match format
     format="%d/%m/%Y" is missing. Your dates are written in another way? 2027-02-13 is "%Y-%m-%d".
  2. PermissionError: report.xlsx
     The file is still open in Excel. Close it, then start the program again.
  3. KeyError: 'Money' or 'Date'
     A name is written in another way. Large and small letters count.
  4. FileNotFoundError: sales.csv
     Open the folder build_it in VS Code, not the folder above it.
  5. Nothing came in the morning
     Was report.xlsx still open in Excel? Then the new one cannot be written. Close it.
     Was the computer on, and were you signed in? Search Windows for "Task Scheduler", look for "My morning report", right click, Run.

REAL TELEGRAM, IF YOU WANT
  In Telegram open @BotFather (with the blue tick), send /newbot, and copy the token. Send any message to your new bot.
  Open https://api.telegram.org/bot<TOKEN>/getUpdates in the browser and copy the number after "chat":{"id":
  Make a file bot.txt in this folder: the token in line 1, the number in line 2. From now on the report arrives in your Telegram.
  Who has the token can use your bot. Never show bot.txt, and never upload it. Telegram can read the file: no names of customers.

YOUR OWN LIST
  Save your list as CSV with the columns Date, Product, Units, Price, and put it here as sales.csv. New sales go to the end of the list.
  A Google Sheet: File, Share, Publish to web, choose the sheet and CSV, and copy the link. Write it in the place of "sales.csv".
  Dates must be day first: in the sheet File, Settings, Locale, India. A change can need a few minutes until it is in the published list.
  Everybody who has this link can read the sheet.
  The laptop can stay off? Then GitHub must do the work: the folder above this one has a version with GitHub Actions, and its README tells you how.

The shop and its sales are invented.
