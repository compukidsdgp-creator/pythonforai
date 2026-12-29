# Mini CRM: from enquiry to sale

Part 2 of the series "Business automation for freelancers". The invented clothing shop gets a diary of its customers: one card for each person with the whole story, one next step with a day for each open deal, and a list for today. New customers come from the lead form, or you add them by hand. Free, on your own computer.

## Try it

You need Python 3.11 or newer.

```
pip install -r requirements.txt
python practice.py
streamlit run desk.py --server.address localhost
```

`practice.py` writes 18 invented enquiries into an empty `shop.db`. All names, numbers and prices are invented.

Do you have part 1, the lead desk? Copy its `shop.db` into this folder, and your enquiries are here. No practice data then.

## The rule that makes it work

An open deal cannot be saved without a next step and a day. The page asks for it, and the database refuses it too:

```sql
CHECK (stage IN ('won', 'lost') OR (next_step IS NOT NULL AND next_on IS NOT NULL))
```

So no open deal can fall off the list. Each one comes back on its day, and stays on the list until you do something. A sold deal needs a price, a lost one needs a reason.

## Two cards, one person

Somebody writes with a phone number first and with an email later: two cards. The desk shows pairs with the same phone or email and asks you.

- **Join** only writes a link. Nothing is copied or deleted. The joined card shows both stories, and new enquiries from the old address land there too.
- **Separate** takes the link back, and both cards are exactly as before. A test proves it.
- **Two people** remembers your answer. A family can share one phone.

The computer never joins by itself.

## Three notes before a call (optional)

With [Ollama](https://ollama.com) and `ollama pull qwen3.5:4b` (3.3 GB) an AI on your computer reads a long story and points at the three notes to read first. It gives back only numbers of notes. Python checks them and shows your own notes, word for word. The AI gets no phone number and no email address of the card. What somebody typed into a message, it can read.

Our first try was different: the AI wrote three lines itself, for 14 invented customers. Every number was right, but some words were wrong. The plan said "Send photos", and the AI wrote "Do not send photos until after 2026-12-22". That try is kept in `tests/first_try.py` and `tests/first_try.json`.

Measured on 29 December 2026 (computer with 4 processor cores, no graphics card): in 8 invented stories with 10 notes each we marked 2 notes that must not be missed, before the AI saw them. The AI pointed at 12 of these 16, in about 8 seconds for each story. It missed 4, for example "never call the home number". So the whole story always stays right below.

## Good to know

- All money is stored in whole paise. Python adds it up, never the AI.
- "Save a copy of shop.db" uses SQLite's own backup. Copying the open file by hand can miss the newest lines.
- The page shows customer data and has no login yet, so it refuses to start without `--server.address localhost`.
- Write only what you need for the sale. No health, no religion, no gossip.
- Nothing is sent to a customer here. That comes in later parts, and only after a person approves it.

Tests: `pip install pytest`, then `pytest`.

`shop.py` is the same file in every project of the series.
