# Night Shift: a daily job that runs while you sleep

Every morning GitHub opens all your websites, saves a report, and sends a Telegram message **only when something changed**.

- **Claude** writes the code, once. The prompt is in [PROMPT.md](PROMPT.md), and the free chat is enough.
- **GitHub Actions** is the computer that does the work.
- **cron-job.org** is the clock. It rings GitHub with one request.

Cost: free. GitHub Actions is free for public repositories, and private ones get a monthly number of free minutes. Claude's free chat has a usage limit.


## Build it yourself: the kit of the video
The folder [`build_it`](build_it) is for beginners: you type one file, 20 lines, step by step. No account at the beginning.
```
python practice_web.py           # three practice websites, and buttons to break them
python my_watch.py               # your program: looks, remembers, sends only news
python check_me.py               # is it right? Six invented mornings
python ring.py you/your-repo     # the bell: wakes your program on GitHub
```
Start with `build_it/READ_ME_FIRST.txt`. Below is the larger version with certificates, times and a report.

## Why another clock?
GitHub has its own schedule, but it can be late. Our own daily job, planned for 05:23 UTC, ran **6 h 33 min late** on 27 December 2026 and **9 h 17 min late** the next day. GitHub's documentation says that runs can be delayed at busy times, and some can be dropped. Measure yours:
```
python how_late.py owner/repo workflow.yml 05:23
```
Then we sent the request of `ring.py` five times to this project's test workflow. Its first job began 4 to 7 seconds later.

## Set it up
1. **Your own repository.** Copy `check_sites.py` and `sites.csv` into it. Copy `night-shift.yml` to `.github/workflows/night-shift.yml`. The default branch must be `main`.
2. **Your websites.** In `sites.csv`, write a name, the address, and words that are only on that page.
3. **Telegram (optional).** Make a bot with @BotFather and send it one message. Open `https://api.telegram.org/bot<TOKEN>/getUpdates` to find your chat id. Save `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` under Settings, Secrets and variables, Actions.
4. **A small key.** GitHub, Settings, Developer settings, Personal access tokens, Fine-grained tokens. Choose **only this repository**, the permission **Actions: Read and write**, and an end date.
5. **Test the key.** `GH_TOKEN` is an environment variable, so the key is never in a file.
   ```
   $env:GH_TOKEN="your-token"        (Windows PowerShell)
   export GH_TOKEN="your-token"      (Mac and Linux)
   python ring.py you/your-repo night-shift.yml
   ```
6. **The clock.** Make a free account on [cron-job.org](https://cron-job.org) and open “Create cronjob”. Press “Import from cURL” and paste the line from:
   ```
   python ring.py you/your-repo night-shift.yml --line
   ```
   This line holds your real key: do not share it or show it on a screen. Check the time zone, press “Test run”, then save. Turn on the message for failed runs.

No import button on your screen? Fill in the same things by hand: the address, request method POST, the three headers and the request body.

## If the bell does not ring
| Number | What it means |
|---|---|
| 401 | The token is wrong or has expired |
| 403 | The token has no “Actions: Read and write” |
| 404 | Wrong repository or file name, or the token has no access to it |
| 422 | Wrong branch, or no `workflow_dispatch:` in the file |

## Good to know
- Check only your own websites, or ones you look after. Once a day is enough.
- “200 OK” only means that some page was sent. That is why every site needs its own words.
- cron-job.org gives no guarantee for the exact second, and it switches a job off after many failures in a row.
- The key is stored on another website. It can start, stop or switch off the workflows of this one repository, but it cannot edit your files. If it is lost, delete it on GitHub at once.
- cron-job.org only sees that GitHub took the request. If the job fails later, look in the Actions tab.
- In a public repository, everybody can see your list of websites and the reports.
- We tested the request to GitHub ourselves. The steps on cron-job.org come from its documentation and its open source code, so a button may look a little different.

## Tests
`pytest -q` runs 24 tests without the internet, on Windows and Linux.

Licence: MIT
