A QUOTATION DESK FOR A SMALL SHOP                 Python for AI

YOU NEED
  Python 3.12 (python.org, tick "Add python.exe to PATH"), VS Code, and Ollama (ollama.com). All three are free.
  A laptop with 8 GB of memory (16 is better). You have built Jarvis or the enquiry desk? Then the AI model may be here already.

START
  Windows:      double-click start_here.bat
  Mac, Linux:   sh start_here.sh
  It installs the packages and brings the AI model (several GB, only once).
  Windows may warn you, because the file comes from the internet. You can open it with Notepad and read it first.

BUILD
  In VS Code: File, Open Folder, build_it. Make the empty file my_quote.py and follow the video.
  Terminal:        Terminal, New Terminal. Save the file first (Ctrl + S), every time.
  Steps 1 to 3:    python my_quote.py
  The page:        streamlit run page.py          (ready. It asks your functions. The first start may ask for an email address: leave it empty and press Enter)
  Test it:         python check_me.py             (6 of 7: your quotation is right. 7 of 7: you solved the challenge, too)
  Stuck?           The finished file of every step is in the folder "steps".

THE USUAL PROBLEMS
  1. No module named prices:          open the folder build_it in VS Code, not the one above it
  2. Ollama does not answer:          open the Ollama app, then press "Read the message" again
  3. UnboundLocalError: each          the if line is wrong: if pieces >= start:
  4. KeyError with a product:         the word must stand in prices.py exactly the same, in small letters
  5. IndentationError:                lines inside def, for and if stand 4 spaces further in

YOUR OWN SHOP
  prices.py: your products and steps. paper.py: SHOP, ADDRESS and TERMS. ai.py: SHOP. Delete orders.db to start with an empty order book.
  Then read ten old messages with it, and compare every number.

BEFORE A REAL SHOP USES IT
  The AI can read a number wrongly. In our test with 30 invented messages it read 22 right and 8 wrong (2 January 2027). doubts(...) warned for 6 of the 8, and it also warned 9 times without a reason, for example because of a date. Read the table and the message before you send anything.
  An order keeps its own copy of the prices, so a change in prices.py does not touch it. Make a copy of orders.db every evening.
  Taxes are not included. Ask the person who does your accounts. The bigger program on GitHub (compukidsdgp-creator/pythonforai, projects/quotation-desk) also locks a sent quotation and checks sizes and extra work.
