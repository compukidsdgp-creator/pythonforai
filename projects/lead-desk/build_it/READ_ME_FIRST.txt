AN ENQUIRY DESK FOR A SMALL SHOP                 Python for AI

YOU NEED
  Python 3.12 (python.org, tick "Add python.exe to PATH"), VS Code, and Ollama (ollama.com). All three are free.
  A laptop with 8 GB of memory (16 is better). You have built Jarvis or the research agent? Then the AI model may be here already.

START
  Windows:      double-click start_here.bat
  Mac, Linux:   sh start_here.sh
  It installs the packages and brings the AI model (several GB, only once).
  Windows may warn you, because the file comes from the internet. You can open it with Notepad and read it first.

BUILD
  In VS Code: File, Open Folder, build_it. Make the empty file my_form.py and follow the video.
  The form:        streamlit run my_form.py
  The board:       streamlit run my_board.py      (in a second terminal, so that the form stays open)
  Ten invented enquiries for the board:   python practice.py
  Test it:         python check_me.py             (6 of 7: your desk is right. 7 of 7: you solved the challenge, too)
  Stuck?           The finished file of every step is in the folder "steps". Steps 1 to 4 are my_form.py, steps 5 and 6 are my_board.py.
  The first start of streamlit may ask for an email address: leave it empty and press Enter.

ON A REAL PHONE (Telegram), instead of the practice phone
  1. In Telegram write /newbot to @BotFather, and copy the token.
  2. Write one message to your new bot. Then open  https://api.telegram.org/bot<TOKEN>/getUpdates  and copy the number after "chat":{"id":
     The page is empty? Write one more message to your bot, and open it again.
  3. Make the file bot.txt here: line 1 the token, line 2 the number. Never give this file to anybody, and never put it on GitHub.

THE USUAL PROBLEMS
  1. 'streamlit' is not recognized:   python -m streamlit run my_form.py
  2. Ollama does not answer:          open the Ollama app, and press Send again
  3. The page does not change:        save the file (Ctrl + S), then press R in the browser
  4. FileNotFoundError enquiries.csv: send one enquiry first, or type: python practice.py
  5. IndentationError:                lines inside if, for and with stand 4 spaces further in

ANOTHER SHOP
  In ai.py change SHOP = "clothing shop" to "sweet shop", "coaching centre" or "salon". In my_form.py change the name. Delete enquiries.csv and sorted.json.
  Then ask it ten questions of your own, and compare. An AI can be wrong: that is why the board has a button for you.

BEFORE A REAL SHOP USES IT
  This is a sample that runs on your computer. A real shop also needs: a phone number field, the customer's permission to contact him, a fixed address on the internet,
  a login for the board, a check against robots, and a backup. The bigger program on GitHub (compukidsdgp-creator/pythonforai, projects/lead-desk) has the first two.
  The board shows what customers wrote. Never give its address to anybody.
