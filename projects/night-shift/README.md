# Night Shift: a daily job that runs while you sleep

Every morning GitHub opens all your websites, saves a report, and sends a Telegram message **only when something changed**.

- **Claude** writes the code, once. The prompt is in [PROMPT.md](PROMPT.md), and the free chat is enough.
- **GitHub Actions** is the computer that does the work.
- **cron-job.org** is the clock. It rings GitHub with one request.

Cost: free. GitHub Actions is free for public repositories, and private ones get a monthly number of free minutes. Claude's free chat has a usage limit.

## Why another clock?
GitHub has its own schedule, but it can be late. Our own daily job, planned for 05:23 UTC, ran **6 h 33 min late** on 27 December 2026 and **9 h 17 min late** the next day. GitHub's documentation says that runs can be delayed at busy times, and some can be dropped. Measure yours:
```
python how_late.py owner/repo workflow.yml 05:23
```
The same job, started by a request, began to work after 4 to 7 seconds (5 tries).

## Set it up
1. **Your own repository.** Copy `check_sites.py` and `sites.csv` into it. Copy `night-shift.yml` to `.github/workflows/night-shift.yml`.
2. **Your websites.** In `sites.csv`, write a name, the address, and words that are only on that page.
3. **Telegram (optional).** Save `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` under Settings, Secrets and variables, Actions.
4. **A small key.** GitHub, Settings, Developer settings, Personal access tokens, Fine-grained tokens. Choose **only this repository**, the permission **Actions: Read and write**, and an end date.
5. **Test the key.** `GH_TOKEN` is an environment variable, so the key is never in a file.
   ```
   python ring.py you/your-repo night-shift.yml
   ```
6. **The clock.** Make a free account on [cron-job.org](https://cron-job.org) and open “Create cronjob”. Press “Import from cURL” and paste the line from:
   ```
   python ring.py you/your-repo night-shift.yml --line
   ```
   Check the time zone, press “Test run”, then save. Turn on the message for failed runs.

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
- The key is stored on another website. Give it as few rights as possible, and make a new one when it ends.
- We tested the request to GitHub ourselves. The steps on cron-job.org come from its documentation and its open source code, so a button may look a little different.

## Tests
`pytest -q` runs 19 tests without the internet, on Windows and Linux.

Licence: MIT
