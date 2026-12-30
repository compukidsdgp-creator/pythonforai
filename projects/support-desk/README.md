# Support desk: tickets, AI drafts, a person sends

Part 4 of the series "Business automation for freelancers". The mails of an invented clothing shop become tickets. The most urgent one stands on top, the AI on your own computer writes a draft from the shop's own documents, and a person reads, changes and sends it.

## Try it without a mailbox, free

You need Python 3.11 or newer and [Ollama](https://ollama.com) with `ollama pull qwen3.5:4b` (3.3 GB).

```
pip install -r requirements.txt
python practice.py
streamlit run desk.py --server.address localhost
```

`practice.py` puts eight invented mails into the folder `inbox`. On a normal computer the AI needs half a minute to a minute for each one. Your answers go into the folder `outbox`. Nothing is sent. "no AI" in the terminal means: Ollama is not running. The tickets are saved anyway, start `python support.py` again later.

## The six steps, and why this order

1. **Save.** The mail gets a number before anything else happens. A crash loses nothing, and the same mail never becomes two tickets.
2. **What kind?** The AI picks one of seven words: damaged, wrong item, late, money back, exchange, question, other. A person can change it on the desk.
3. **Until when?** Python, not the AI. `client.toml` says how many open hours each kind may wait. A word like "wedding" or "tomorrow" makes it one hour. The clock starts with the oldest mail that has no answer. The earliest deadline stands on top, so an old small question also gets its turn.
4. **A draft**, only from the paragraphs in the folder `documents`.
5. **Compare.** Python looks for numbers, promises and a missing "if" that do not fit to your paragraphs, and shows ⚠️.
6. **A person** reads, changes and sends.

## Make it your own

Keep one clean copy of this folder for each client. Change:

- `documents/*.md`: the client's own rules. A line with `##` is the title of a paragraph. Write the rules in English and start a condition with "if": the comparison only knows if, only, unless, until and cannot.
- `client.toml`: name, kind of business, opening hours, hours for each kind, urgent words.
- the eight mails in `practice.py`: real questions of the client, without names and numbers.

Delete `shop.db`, `inbox` and `outbox` after the practice.

## Connect a real mailbox

1. Make a new Gmail address for tests. Later, use an address that gets only mails of customers.
2. Turn on 2-Step Verification, then make an app password at myaccount.google.com/apppasswords. (Not possible in many work or school accounts. If you change the Google password, the app password stops.)
3. Copy `secrets.toml.example` to `secrets.toml` and fill it in. Never upload this file.
4. `python support.py 5` looks for new mail every 5 minutes. IMAP is always on in Gmail. Only unread mails become tickets, so do not open them in Gmail first. Newsletters, automatic mails and "not delivered" messages stay unread in Gmail: look at them there.

We tested the mailbox part with a small imitation of a mail server, not with a real customer mailbox. Start with your test address.

## How good is it? (measured on 30 December 2026, 30 invented mails, qwen3.5:4b)

- The kind of the mail: 28 of 30 right.
- The drafts: we read all 30. 19 could go out unchanged, 11 could not. Python's comparison found 2 of these 11, only reading found the other 9. It also warned twice without need.
- The most expensive mistake: a customer did not like the colour, and the AI promised the money within 5 working days. The number is right, but the shop's rule says “if we do not have the right item in your size”. In our first test nobody was warned (`tests/first_run.json`). Then we told the AI to keep every condition, and it dropped the “if” again. Now Python looks for it and warns. The AI does not write the same draft on every computer: in one recording it wrote a wrong “if” instead, and only the number 7 gave it away.
- About 25 seconds for each mail on a computer with 4 processor cores and no graphics card.

## What it does not do

- It does not understand the meaning. A wrong sentence without a number, a promise word or an "if" is not found. That is why a person reads every draft.
- Any "if" in the draft is enough for the comparison, also a wrong one. What you type yourself into a draft without a warning is not checked.
- There is no weekly closing day in the clock.
- All paragraphs are given to the AI each time. That fits for a few pages. For hundreds of pages you need a search step first.
- The desk has no login. Keep it on your own computer. Files in a mail are not opened, only counted.
- There is no delete button yet. Agree with the client on how long mails are kept.

## Together with the other parts

Put this folder's `SHOP_DB` on the file of the WhatsApp desk (part 3): `set SHOP_DB=C:\shop\shop.db`. A chat where the bot called a person is then a ticket too. You send that answer from the WhatsApp desk. The same `customers` table serves the mini CRM (part 2).

## Test

`pip install pytest` and `pytest -q`. The real AI: `python tests/real_run.py`.

MIT licence. All people, addresses and numbers are invented.
