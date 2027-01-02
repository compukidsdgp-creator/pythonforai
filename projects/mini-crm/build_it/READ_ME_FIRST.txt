A CUSTOMER DIARY FOR A SMALL SHOP                Python for AI

YOU NEED
  Python 3.12 (python.org, tick "Add python.exe to PATH") and VS Code. Both are free. No AI and no account.

START
  Windows:      double-click start_here.bat
  Mac, Linux:   sh start_here.sh
  Windows may warn you, because the file comes from the internet. You can open it with Notepad and read it first.

BUILD
  In VS Code: File, Open Folder, build_it. Make the empty file my_diary.py and follow the video.
  Run it:          streamlit run my_diary.py
  Practice data:   python practice.py             (eight invented customers, the days are counted from today)
  Test it:         python check_me.py             (6 of 7: your diary is right. 7 of 7: you solved the challenge, too)
  Stuck?           The finished file of every step is in the folder "steps".
  After step 2 the table gets two more columns. Delete diary.db once: the program makes a new one.
  The first start of streamlit may ask for an email address: leave it empty and press Enter.

THE MORNING MESSAGE
  python morning.py   sends today's list to the practice phone.
  Real phone (Telegram): write /newbot to @BotFather and copy the token. Write one message to your new bot.
     Open  https://api.telegram.org/bot<TOKEN>/getUpdates  and copy the number after "chat":{"id":   (empty? write once more, open again)
     Make the file bot.txt here: line 1 the token, line 2 the number. Never give this file to anybody.
  Every morning by itself, on Windows: Task Scheduler, Create Basic Task, Daily, 9:00, Start a program:
     Program: the path that  where python  shows.   Arguments: morning.py   Start in: this folder. The computer must be on.

THE USUAL PROBLEMS
  1. 'streamlit' is not recognized:         python -m streamlit run my_diary.py
  2. table orders has 2 columns but 4 values were supplied, or no such column: step:   delete diary.db
  3. Saved, but gone after a restart:       db.commit() is missing
  4. database is locked:                    close the program that shows diary.db, and try again
  5. IndentationError:                      lines inside if, else and for stand 4 spaces further in

BEFORE A REAL SHOP USES IT
  One computer, one person. There is no login, and no backup: copy diary.db to another disk every evening.
  Write only what the work needs, and show the diary to nobody who does not need it. The bigger program in the folder above (mini-crm) can do more.
