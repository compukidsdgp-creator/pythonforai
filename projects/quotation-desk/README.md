# Quotation desk: from a message to a PDF quotation, and with one click to the order

Part 5 of the series "Business automation for freelancers". A customer of an invented clothing shop writes what he needs. The AI on your own computer reads it into a table, Python compares the table with the customer's words and takes the prices from the list, a person sends a clean PDF. When the customer says yes, one click makes the order.

## Build it with the video

The folder `build_it` is the small version that you type yourself: my_quote.py. You need Python 3.12, VS Code and Ollama (model `gemma4:e2b`). Start with `start_here.bat` (Windows) or `sh start_here.sh`; the file of every step is in `build_it/steps`.

```
python my_quote.py             # steps 1 to 3
streamlit run page.py          # the page that asks your functions
python check_me.py             # 7 checks, the last one is the challenge
```

How well does the AI read? 30 invented messages on 2 January 2027: 22 right, 8 wrong. `doubts` warned for 6 of the 8, and 9 times without a reason. Every line: `tests/real_read_gemma4_e2b.txt`.

The rest of this page is about the bigger version in this folder.

## Try it without a mailbox, free

You need Python 3.11 or newer and [Ollama](https://ollama.com) with `ollama pull qwen3.5:4b` (3.3 GB).

```
pip install -r requirements.txt
python practice.py
streamlit run desk.py --server.address localhost
```

`practice.py` lets the AI read five invented requests and puts five drafts on the desk. It needs up to a minute for each one, and Ollama must be running. The PDFs and mails go into the folder `outbox`. Nothing is sent.

## The five steps, and why this order

1. **The AI reads** the message into lines: product, details, pieces. It never sees or writes a price.
2. **Python compares** the table with the message: is every number of the table in the message, is a number, a size or a colour of the message missing in the table, was a total counted twice, does the customer want something that costs extra?
3. **The price comes from the list**, `prices.csv`. All sizes of one product count together: 20 M, 25 L and 15 XL are 60 kurtas, and 60 kurtas have the price for 50 and more.
4. **A person checks and sends.** At this moment the prices are locked. A new price list changes only new drafts.
5. **The customer says yes, one click makes the order**, with exactly the same lines and prices. Five clicks still make one order.

A quotation is valid for ten days (`valid_days`). After that the button is locked, and you make a new version with today's prices. A new version (Q-2027-001-2) also locks the old one.

## Make it your own

Keep one clean copy of this folder for each client. Change:

- `prices.csv`: product, from how many pieces, price. Every product needs a price from 1 piece. You can edit it with Excel, but save it as "CSV UTF-8".
- `client.toml`: name, address, delivery cost, days, the lines below the total, the words that cost extra, and the sizes and colours (or paper formats) that must not get lost.
- the requests in `practice.py`: real messages of the client, without names and numbers.

Delete `shop.db` and `outbox` after the practice.

## Connect a mailbox

Make a new Gmail address for tests, turn on 2-Step Verification, make an app password at myaccount.google.com/apppasswords, copy `secrets.toml.example` to `secrets.toml` and fill it in. Never upload this file. The desk only sends. New requests you paste into "New request".

## How good is it? (measured on 30 December 2026, 25 invented messages, qwen3.5:4b)

- 20 of 25 messages gave the table that we had expected. The 5 others all got a warning. In 2 of these 5 the number of pieces was wrong (35 shirts became 10, "do darjan" became 1), the other 3 had an empty line too much. 9 right ones got a warning too, most of them because a person should look (a saree that the shop does not sell, a logo, dozens, a budget).
- The most expensive mistake: “100 T-shirts with our logo, 50 M, 50 L” became 200 T-shirts in our first test, without any warning (`tests/first_run.json`). We told the AI never to count a total twice. In the second test it made 150 of it (`tests/second_run.json`). Then we gave the size its own field in the form for the AI, and in the third test it was right: 50 M, 50 L. The comparison now also counts how often each number stands in the message.
- We made the rules with these 25 messages, so new messages can give worse results. Test with real ones of your client before you trust it.
- Your computer can give another answer to the same message. In one of our recordings the AI wrote a second line for Joya, “school function kurtas”, and the desk warned. Delete such a line, tick the box and send.
- About 21 seconds for each message on a computer with 4 processor cores and no graphics card.

A name in letters that no font knows (Tamil, for example) is stopped before sending, with a clear message. Add the Noto font of this language to `fonts` and to `pdf.py`.

## What it does not do

- It adds no tax and gives no tax advice. The invoice is another part of the series.
- It does not know what a logo, a print or a special wish costs. It only warns, a person decides.
- The comparison finds a number, a size or a colour that got lost. "M" and "L" mixed up, or the wrong product, only a person sees.
- It does not count dozens. It warns, and you count.
- It does not read the customer's "yes" by itself. You press the button.
- The desk has no login. Keep it on your own computer.

## Fonts

The folder `fonts` holds Noto Sans, Noto Sans Devanagari and Noto Sans Bengali (SIL Open Font License, see `fonts/OFL.txt`), so that the rupee sign and Hindi or Bengali names look right in every PDF.

## Test

`pip install pytest` and `pytest -q`. The real AI: `python tests/real_run.py`.

MIT licence for the code. All people, addresses and prices are invented.
