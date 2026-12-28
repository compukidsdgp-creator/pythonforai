# The prompt for Claude

Paste this into Claude. The free chat is enough. Then read the code before you use it.

> Write a small Python program for me, only the standard library.
> It reads `sites.csv` (name, url, must_have) and opens every website once.
> A site is fine when it answers without an error **and** the page has the words in `must_have`.
> If the first try fails, wait 5 seconds and try once more.
> Save a table in `report.md` and add one line per site to `history.csv`.
> Send a Telegram message **only when something changed** since the last check. Read the two keys from the environment, and never print them.
> Then write the GitHub Actions workflow. It starts only by `workflow_dispatch`, stops after 10 minutes, never runs twice at the same time, and commits the two files.
> Also write tests that need no internet.

**Then ask:** "What can go wrong with this at night, when nobody is looking?"
