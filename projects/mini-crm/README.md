# Mini CRM: from enquiry to sale

Part 2 of the series "Business automation for freelancers". The invented clothing shop gets a diary of its customers: one card for each person with the whole story, one next step with a day for each open deal, and a list for today. Free, on your own computer.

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

## Three lines before a call (optional)

With [Ollama](https://ollama.com) and `ollama pull qwen3.5:4b` (3.3 GB) an AI on your computer reads the story and writes what the customer wants, what happened last, and what to be careful about. Python compares every number with the story and throws away a line with a number that is not there. A wrong word is not found this way, so the whole story stays on the same page. The AI gets no phone number and no email address from the card. What you or a customer typed into a message, it can read.

MEASURED

## Good to know

- All money is stored in whole paise. Python adds it up, never the AI.
- "Save a copy of shop.db" uses SQLite's own backup. Copying the open file by hand can miss the newest lines.
- The page shows customer data and has no login yet, so it refuses to start without `--server.address localhost`.
- Write only what you need for the sale. No health, no religion, no gossip.
- Nothing is sent to a customer here. That comes in later parts, and only after a person approves it.

Tests: `pip install pytest`, then `pytest`.

`shop.py` is the same file in every project of the series.
