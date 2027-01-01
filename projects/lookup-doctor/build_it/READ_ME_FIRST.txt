VLOOKUP, INDEX-MATCH, XLOOKUP, AND YOUR OWN LOOKUP DOCTOR             Python for AI

You type three formulas into one bill, break the file on purpose, and write 13 lines of Python that look for risky VLOOKUPs in a whole folder.

YOU NEED
  Excel for Microsoft 365, Excel 2021 or newer, or LibreOffice 24.8 or newer (free, libreoffice.org).
  Excel for the web: upload shop.xlsx to OneDrive (onedrive.com) and open it there.
  Excel 2016 and 2019 have no XLOOKUP. Everything else of the lesson works there.
  For the Python part: VS Code and Python 3.9 or newer.
  The video shows LibreOffice. shop.xlsx is a normal Excel file.
  LibreOffice needs one setting, once: Tools, Options, LibreOffice Calc, Formula, Formula syntax: "Excel A1". Without it the formulas show #NAME?.

DO IT
  1. Unzip this folder. Double-click start_here.bat (Mac, Linux: sh start_here.sh). It installs one package, openpyxl.
  2. Open shop.xlsx. Yellow bar in Excel? Press Enable Editing. Fill the three price columns in the sheet Bill, as in the video.
  3. Save the file, and close it.
  4. In VS Code: File, Open Folder, build_it. Make an empty file with the name my_doctor.py, type the 13 lines.
  5. In the terminal:   python my_doctor.py

  Is it right?   python check_me.py     (7 of 7 means that you solved the challenge, too)
  Mac, Linux: python3 in the place of python.
  Stuck?  All formulas and both Python files are in the folder "steps".

THE FIVE USUAL PROBLEMS
  1. The program does not take the formula
     Some computers want ; in the place of the comma.
  2. #NAME?
     LibreOffice: the setting "Excel A1" above is missing. Excel: a spelling mistake, or your Excel has no XLOOKUP.
  3. #N/A
     The code is not in the list. Often there is a space behind it: =TRIM(A2) takes it away.
  4. PermissionError, or the check does not see your work
     Save shop.xlsx and close it, then start again.
  5. No file is found by my_doctor.py
     Open the folder build_it in VS Code, not the folder above it.

GOOD TO KNOW
  Step 1 without FALSE: your program can show another wrong price than 480. Wrong is wrong.
  my_doctor.py only reads. It changes nothing in your files.
  Your own files: put copies into the folder office. Old .xls files: save them as .xlsx first.
  VLOOKUP with TRUE is right for steps in order, such as a discount or a grade. The doctor warns there, too: look at it yourself.
  A 0 at the end means FALSE, too. The doctor of the video warns there as well; those formulas are fine.
  Fresh files: python make_files.py makes shop.xlsx and the office files again, and your formulas are gone.
  The shop, the prices and the files are invented.
