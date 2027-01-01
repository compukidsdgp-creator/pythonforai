YOUR EXCEL DASHBOARD, MADE BY PYTHON             Python for AI

You type one file, 30 lines. It turns 144 raw sales into an Excel dashboard with living formulas: totals, regions, a chart.

YOU NEED
  A computer with Windows, Mac or Linux, VS Code, and Python 3.9 or newer.
  A program that opens Excel files: Microsoft Excel, the free Excel for the web, or LibreOffice (free, libreoffice.org).
  The video shows LibreOffice. The file is a normal .xlsx file.
  Excel for the web: upload dashboard.xlsx to OneDrive (onedrive.com) and open it there. A double-click does not open it.

BUILD
  1. Unzip this folder. Double-click start_here.bat (Mac, Linux: sh start_here.sh). It installs one package, openpyxl.
  2. In VS Code: File, Open Folder, build_it. Make an empty file with the name my_dashboard.py, and follow the video.
  3. Save, then in the terminal:   python my_dashboard.py
  4. Double-click dashboard.xlsx in the folder. Close it before you start the program again.

  Is it right?   python check_me.py     (7 of 7 means that you solved the challenge, too)
  Mac, Linux: python3 in the place of python.
  Stuck?  The finished file of every step is in the folder "steps". Copy its text into my_dashboard.py.

THE FIVE USUAL PROBLEMS
  1. PermissionError: dashboard.xlsx
     The file is still open. Close it in Excel or LibreOffice, then start the program again.
  2. No such file or directory: data/sales.csv
     Open the folder build_it in VS Code, not the folder above it and not one file.
  3. Units sold is 0
     A CSV file holds only text. The line row[3:] = map(int, row[3:]) is missing.
  4. IndentationError
     The lines inside "for" need four spaces, the line inside "if" needs eight.
  5. ##### in a cell
     The column is too narrow. Make it wider with the mouse, or use look.py.

GOOD TO KNOW
  Python writes the formulas, and Excel calculates them when you open the file. Change a sale, and the dashboard changes.
  New sales belong in data/sales.csv. Then start the program again: it makes a new dashboard.xlsx and writes over the old one.
  Changes that you typed into the old dashboard.xlsx are lost then. Save it under another name if you want to keep it.
  Prices like 410.50? int knows only whole numbers. Write float in the place of int.
  The shop and its sales are invented.
