YOUR NIGHT WATCH: IT LOOKS AT YOUR WEBSITES WHILE YOU SLEEP       Python for AI

You type one file, 20 lines. It opens every website of your list. Is a page broken, gone or replaced? Then one message comes to your phone.
Then GitHub runs it, and a free clock, cron-job.org, wakes GitHub every morning. Your laptop can stay off.

YOU NEED
  A computer with Windows, Mac or Linux, VS Code, and Python 3.9 or newer.
  No account at the beginning: three practice websites and a practice phone run on your computer.
  Only for the last step: a free GitHub account, a free account at cron-job.org, and your own Telegram bot.

BUILD
  1. Unzip this folder. Double-click start_here.bat (Mac, Linux: sh start_here.sh).
  2. In VS Code: File, Open Folder, build_it. Terminal, New Terminal. Start the practice internet:   python practice_web.py
     Leave it open. Open a second terminal with the plus sign.
  3. Make an empty file with the name my_watch.py, and follow the video. Save, then in the second terminal:   python my_watch.py
  4. Break a practice website with the buttons, and run your program again.
  Start with a fresh memory?  Delete the file yesterday.txt.

  Is it right?   python check_me.py     (7 of 7 means that you solved the challenge, too)
  Mac, Linux: python3 in the place of python.
  Stuck?  The finished file of every step is in the folder "steps". Copy its text into my_watch.py.

YOUR OWN WEBSITES
  Open sites.csv in VS Code, not in Excel. One line is one website: a name in English letters, the address, and words that are ONLY on this page.
  Take words that stand in the page itself. Some pages are built later by JavaScript: then your program does not see these words, and says PROBLEM.
  Words in Hindi or Bengali?  Put this line below the request:   page.encoding = "utf-8"
  No comma in the words. Look only at websites that are yours or that you take care of, and once a day is enough.

A MESSAGE IS A REASON TO LOOK, NOT A PROOF
  Open the page yourself first. Sometimes the way to it was cut for a moment, and some hosting firms refuse a computer of GitHub for a while: it happened to us in our first run, and a minute later all was fine.
  The opposite is possible, too: no message when the bell did not ring. So look at the page Actions from time to time.

THE FIVE USUAL PROBLEMS
  1. Every website has a PROBLEM
     Is the window Practice internet open? On GitHub: are your own websites in sites.csv? The practice addresses 127.0.0.1 exist only on your computer.
  2. KeyError: 'words'
     The first line of sites.csv must be   name,url,words
  3. No message comes, but there is a PROBLEM
     It was there yesterday, too. Delete yesterday.txt and run again.
  4. The program stops at a dead website
     try and except requests.RequestException are missing.
  5. The bell does not ring
     Run ring.py and read the number. 401: the token is wrong or too old. 403 or 404: Actions: Read and write is missing, the token is not for this repository, or the name is wrong. 422: no workflow_dispatch in the file, or a branch that is not main.

ON GITHUB, WITH THE LAPTOP OFF
  1. Your Telegram bot: in Telegram open @BotFather (with the blue tick), send /newbot, and copy the token. Send any message to your new bot.
     Open https://api.telegram.org/bot<TOKEN>/getUpdates in the browser and copy the number after "chat":{"id":
     The page is empty? Write one more message to your bot, and open it again.
  2. Write your own websites into sites.csv. On github.com: the plus sign, New repository. Give it a name, choose Private, tick "Add README", Create repository.
     Then Add file, Upload files: my_watch.py, send.py, sites.csv. Commit changes. (In a public repository everybody can read your list.)
  3. Add file, Create new file. Its name:  .github/workflows/night.yml      Copy the text of night.yml from this folder into it. Commit.
  4. Settings, Secrets and variables, Actions, New repository secret: BOT_TOKEN with the token of your bot, CHAT_ID with the number.
  5. Actions, Night watch, Run workflow. A green tick: the program ran. A red cross: click on it and read the last lines.
  All fine means no message. So once write wrong words into one line of sites.csv, run it, and look at your phone. Then the right words again.

THE BELL
  1. The token for the bell (this is not the token of your bot). On GitHub: your picture, Settings, Developer settings, Personal access tokens, Fine-grained tokens, Generate new token.
     Only select repositories: this one. Permissions, Actions: Read and write. Nothing else. An end date. Copy it, GitHub shows it only once.
  2. Try it:   python ring.py you/your-repo       (your name and the name of your repository)
     It asks for the token. Paste it and press Enter. You see nothing while you paste: that is right.
  3. Make a free account at cron-job.org. Print your line:   python ring.py you/your-repo --line
     There: Create cronjob, Import from cURL, paste the line, and write your token in the place of YOUR_TOKEN.
     No Import from cURL? By hand: the address is the last part of the line, the method is POST, the three parts after -H are headers, and the body is {"ref":"main"}
  4. Every day at 6:07, and look at the time zone: Asia/Kolkata. Press Test run: a number that begins with 2 is good, and on GitHub, Actions, there is a new run. Then save. Switch on the message for failures.
     We have not run the part at cron-job.org ourselves: these steps come from its documentation, and the buttons can look a little different. The request itself is the one that ring.py sends, and that one we have filmed.
     Not 6:00: at the full hour everybody rings.
  The token now lies at another website. So it may do only one thing in one repository. Lost? Delete it on GitHub at once. Write its end date into your calendar: then make a new one.

WHY NOT GITHUB'S OWN CLOCK?
  GitHub has one: schedule. We looked at five daily jobs of ours, 26 December 2026 to 2 January 2027: every single run was late, between 4 hours 22 minutes and 9 hours 17 minutes. Yours can be faster.
