A BOT FOR THE MESSAGES OF A SHOP                 Python for AI

YOU NEED
  Python 3.12 (python.org, tick "Add python.exe to PATH"), VS Code, and Ollama (ollama.com). All three are free.
  A laptop with 8 GB of memory (16 is better). You have built Jarvis or the enquiry desk? Then the AI model may be here already.

START
  Windows:      double-click start_here.bat
  Mac, Linux:   sh start_here.sh
  Windows may warn you, because the file comes from the internet. You can open it with Notepad and read it first.

BUILD
  In VS Code: File, Open Folder, build_it. Make the empty file my_bot.py and follow the video.
  Talk to it:   python practice_chat.py          (you are the customer Asha. Another name: python practice_chat.py Ravi)
                After every change: close the chat window, save the file, start it again.
  Test it:      python check_me.py               (6 of 7: your bot is right. 7 of 7: you solved the challenge, too)
  Stuck?        The finished file of every step is in the folder "steps".

THE USUAL PROBLEMS
  1. Ollama does not answer:            open the Ollama app, then ask again
  2. my_bot.py has no def reply:        save the file (Ctrl + S), and start the chat again
  3. Always "A person ... will answer": the AI found nothing that fits. Is the answer in ANSWERS? Give it a clear title
  4. The chat shows the old answer:     close the chat window and start it again
  5. IndentationError:                  lines inside def, if and for stand 4 spaces further in

THE PHONE OF THE SHOP
  send(...) writes on the practice phone, a window on this computer. For a real phone (Telegram): write /newbot to @BotFather and copy the token. Write one message to your new bot.
  Open  https://api.telegram.org/bot<TOKEN>/getUpdates  and copy the number after "chat":{"id":   (empty? write once more, open again)
  Make the file bot.txt here: line 1 the token, line 2 the number. Never give this file to anybody.

YOUR OWN SHOP
  Change ANSWERS and TROUBLE in my_bot.py, and SHOP in ai.py. A complaint with a word that is not in TROUBLE can be missed: add the words of your customers, also in Hindi letters ("फटा", "ख़राब").

THE OFFICIAL DOOR TO WHATSAPP (needs a Meta account. We have tested it with messages in Meta's published format, not with a real business number)
  1. developers.facebook.com: make an app with the use case "Connect with customers through WhatsApp". Meta gives you a test number. It can write to up to 5 numbers that you add.
  2. Set four secrets in the terminal, never in the code: WA_TOKEN (access token), WA_PHONE_ID (phone number ID), WA_APP_SECRET (app secret), WA_VERIFY (a word that you invent).
        Windows command prompt:  set WA_VERIFY=...        Mac, Linux:  export WA_VERIFY=...
  3. python whatsapp.py
  4. Meta needs an https address. For a test, in a second terminal:  cloudflared tunnel --url http://localhost:8000
  5. In the app, WhatsApp, Configuration: that address with /webhook at the end, and your WA_VERIFY word. Then subscribe to "messages".
  Why not a tool that scans a QR code? That is an unofficial door: WhatsApp's terms do not allow it, and your number can be banned.

WHAT META CHARGES AND ASKS (checked on 29 December 2026, India, before tax. Look again before you plan)
  A customer writes to you: free. Your reply within 24 hours: the first 1,000 a month for each number are free, then 0.115 rupees each.
  24 hours after the customer's last message you may only send templates that Meta has approved. This bot sends none.
  There must be a way to a person, and STOP must be respected. A general chatbot about everything is not allowed, a bot about your own shop is.

BEFORE A REAL SHOP USES IT
  The computer must be on all the time, and the list QUIET is forgotten when the program stops: a real shop writes it into a database.
  The bigger program in the folder above (whatsapp-desk) does that, counts the replies, and gives the shopkeeper a desk to answer from.
