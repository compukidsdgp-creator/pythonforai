# Mini CRM: from enquiry to sale

Part 2 of the series "Business automation for freelancers". The invented clothing shop gets a diary of its customers: one card for each person with the whole story, one next step with a day for each open deal, and a list for today. New customers come from the lead form, or you add them by hand. Free, on your own computer.

## Build it with the video

The folder `build_it` is the small version that you type yourself: my_diary.py. You need Python 3.10 or newer and VS Code. No AI and no account. Start with `start_here.bat` (Windows) or `sh start_here.sh`; the file of every step is in `build_it/steps`.

```
streamlit run my_diary.py     # your diary
python practice.py             # eight invented customers
python morning.py              # today's list on the practice phone
python check_me.py             # 7 checks, the last one is the challenge
```

The rest of this page is about the bigger version in this folder.

## Try it

You need Python 3.11 or newer.

```
pip install -r requirements.txt
python practice.py
streamlit run desk.py --server.address localhost
```

`practice.py` writes 18 invented enquiries into an empty `shop.db`. All names, numbers and prices are invented.

For the button "Three notes before the call" you also need [Ollama](https://ollama.com), which runs an AI on your own computer, and its model, a download of 3.3 GB. Everything else works without it.

```
ollama pull qwen3.5:4b
```

## Make it your own

Keep one clean copy of this folder for each client, so two shops never share a file. Write the client's name into `client.toml`, start `desk.py` without the practice data, and add the first customers by hand under People. It fits every business that talks to customers more than once: a coaching centre, a tailor, a repair shop.

## One file for part 1 and part 2

Do you have part 1, the lead desk? Let both programs use the same file, then every new enquiry from the form appears here at once. Set `SHOP_DB` in every terminal before you start a program (no practice data then):

- Windows: `set SHOP_DB=C:\shop\shop.db` (in PowerShell: `$env:SHOP_DB="C:\shop\shop.db"`)
- Mac, Linux: `export SHOP_DB=$HOME/shop/shop.db`

Only want to look at the old enquiries? Stop the lead desk first, delete any practice `shop.db`, `shop.db-wal` and `shop.db-shm` here, then copy its `shop.db` into this folder. Is there still a `shop.db-wal` next to it after stopping? Then the newest lines are in there: open the lead desk's file with `SHOP_DB` instead of copying.

## The rule that makes it work

An open deal cannot be saved without a next step and a day. The page asks for it, and the database refuses it too:

```sql
CHECK (stage IN ('won', 'lost') OR (trim(coalesce(next_step, '')) != '' AND next_on IS NOT NULL))
```

So no open deal can fall off the list. Each one comes back on its day, and stays on the list until you do something. A sold deal needs a price, a lost one needs a reason, and the page counts the reasons. Clicked by mistake? **Open again**.

## Two cards, one person

Somebody writes with a phone number first and with an email later: two cards. The desk shows pairs with the same phone or email and asks you.

- **Join** only writes a link. Nothing is copied or deleted. The joined card shows both stories, and later enquiries from the old address land there too, when both programs use one file.
- **Separate** takes the link back. The card leaves with everything that was its own, also with cards that were joined to it before. Tests prove it.
- **Two people** remembers your answer for the whole group. A family can share one phone. **Ask again** takes the answer back.

The computer never joins by itself.

## Three notes before a call (optional)

With [Ollama](https://ollama.com) and `ollama pull qwen3.5:4b` (3.3 GB) an AI on your computer reads a long story and points at the three notes to read first. It gives back only numbers of notes. Python checks them and shows your own notes, word for word. The AI gets no phone number and no email address of the card. What somebody typed into a message, it can read.

Our first try was different: the AI wrote three lines itself, for 14 invented customers. Every number was somewhere in the story, so our check with Python passed all of them, but some meanings were wrong. The plan for 22 December said "Send photos", and the AI wrote "Do not send photos until after 2026-12-22". That try is kept in `tests/first_try.py` and `tests/first_try.json`.

Measured on 29 December 2026 (computer with 4 processor cores, no graphics card): in 8 invented stories with 10 notes each we marked 2 notes that must not be missed, before the AI saw them. The AI pointed at 12 of these 16, in about 8 seconds for each story. It missed 4, for example "never call the home number". So the whole story always stays right below.

## Good to know

- All money is stored in whole paise. Python adds it up, never the AI.
- "Save a copy of shop.db" uses SQLite's own backup. Copying the open file by hand can miss the newest lines. Keep a copy on another disk too.
- The page shows customer data and has no login yet, so it refuses to start without `--server.address localhost`.
- Write only what you need for the sale. No health, no religion, no gossip. There is no delete button yet.
- Nothing is sent to a customer here. That comes in later parts, and only after a person approves it.

Tests: `pip install pytest`, then `pytest`.

`shop.py` is the same file in every project of the series.
