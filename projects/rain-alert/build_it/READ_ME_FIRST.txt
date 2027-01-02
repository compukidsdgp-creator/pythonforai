YOUR RAIN ALERT: THE PHONE SAYS IT BEFORE IT RAINS             Python for AI

You type one file, 20 lines. It asks a free weather service about your city. Only when rain is likely today, a message comes: Take an umbrella!
Then GitHub starts it every morning, and your laptop can stay off.

YOU NEED
  A computer with Windows, Mac or Linux, VS Code, Python 3.9 or newer, and internet.
  No account and no key. The message arrives on a practice phone, a window on your computer.
  Only for the last step: a free GitHub account, and your own Telegram bot.

BUILD
  1. Unzip this folder. Double-click start_here.bat (Mac, Linux: sh start_here.sh).
  2. In VS Code: File, Open Folder, build_it. Make an empty file with the name my_rain.py, and follow the video.
  3. Save, then in the terminal:   python my_rain.py
  4. Another city: change the line city = "Kolkata". Write the name in English.

  Is it right?   python check_me.py     (7 of 7 means that you solved the challenge, too)
  Mac, Linux: python3 in the place of python.
  Stuck?  The finished file of every step is in the folder "steps". Copy its text into my_rain.py.

THE FIVE USUAL PROBLEMS
  1. The time is wrong, in India 5 hours and 30 minutes
     question["timezone"] = "auto" is missing, or it stands below the line with requests.get.
  2. KeyError: 'hourly'
     question["hourly"] = "precipitation_probability" is missing or has a typing mistake.
  3. There is no place with the name ...
     Write the city in English, without the country. A small village? Take the next town.
  4. No internet, or the weather service does not answer
     Wait a minute and try again. A school or office network can block it.
  5. "No rain today"
     This is right when the sun shines. Test with a city where it rains today.

THE ALERT EVERY MORNING, WITH THE LAPTOP OFF
  1. Your Telegram bot: in Telegram open @BotFather (with the blue tick), send /newbot, and copy the token. Send any message to your new bot.
     Open https://api.telegram.org/bot<TOKEN>/getUpdates in the browser and copy the number after "chat":{"id":
  2. Write your own city into my_rain.py again. On github.com: New repository, tick "Add README", Create repository. Then Add file, Upload files: my_rain.py, places.py, send.py. Commit changes.
  3. Add file, Create new file. Its name:  .github/workflows/rain.yml      Copy the text of rain.yml from this folder into it. Commit.
  4. Settings, Secrets and variables, Actions, New repository secret: BOT_TOKEN with the token, CHAT_ID with the number.
  5. Actions, Rain alert, Run workflow. A green tick: the program ran. A red cross: click on it, then on rain. The reason stands above the last line.
  On a dry day green does not test your bot. So once write a city where it rains today, press Run workflow, and look at your phone. Then your own city again.
  GitHub can start a planned run late, also by hours: five daily jobs of ours came 4 to 9 hours late, every day. So look at the time of the first alerts.
  If that is too late, ring the button from outside with the free clock cron-job.org: our video "Automate GitHub with Claude and cron-job.org" shows it, and its folder night-shift/build_it has the bell. Use  ring.py you/your-repo rain.yml In a public repository it pauses the plan after 60 days without a change.
  Who has the token can use your bot. It belongs into the Secrets, never into a file that you upload. On your own computer you can use bot.txt: the token in line 1, the number in line 2.

THE NUMBERS
  60 means: in 60 of 100 such hours it rains. The number at 15:00 is for the hour before, from 14:00 to 15:00. A forecast is a chance, not a promise.
  Weather data by Open-Meteo.com, CC BY 4.0. The free service is only for private use, not for a shop or a firm, and for less than 10,000 questions a day.
