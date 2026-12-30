# Invoice desk: from an order to a GST invoice, an email and a receipt

Part 6 of the series "Business automation for freelancers". The order of an invented clothing shop becomes a tax invoice as a PDF, goes out by email, and every payment gets a receipt. There is no AI in this part: a bill must not guess.

**This is a programming lesson, not tax advice.** You type the codes and rates. Ask an accountant before a real shop uses it.

## Try it without a mailbox, free

You need Python 3.11 or newer. No AI model, no account.

```
pip install -r requirements.txt
python practice.py
streamlit run desk.py --server.address localhost
```

`practice.py` puts four invented orders into `shop.db`. The PDFs and mails go into the folder `outbox`. Nothing is sent.

**Together with part 5:** both programs use the same tables. Set `SHOP_DB` to one file for both (Windows: `set SHOP_DB=C:\shop\shop.db`, Mac and Linux: `export SHOP_DB=~/shop/shop.db`), and every order of the quotation desk appears here. `client.toml` is then read from the folder of this file, if there is one, so put the settings of both programs into it. Write every name only once: `shop`, `address` and `contact` stand in both, and a name that stands there twice is an error.

## The five steps, and why this order

1. **Read the order.** Nothing is typed again, so nothing can be typed wrong.
2. **What may this shop write?** `gst = "regular"`: tax invoice. `"composition"`: bill of supply. `"no"`: a bill without tax, because a shop that is not registered must not collect GST (section 32 of the CGST Act).
3. **Count the tax** in whole paise, with the rates of `items.csv`, once for each rate. A delivery charge takes the rate of the goods.
4. **Give the next number and lock.** First everything is checked, also whether the PDF has the letters of the name. Number and invoice are saved together or not at all, so there is no gap. In April the count starts again.
5. **Write down the money.** Every payment gets a receipt with its own number, never more than the open rest, and one UPI reference only once.

A wrong invoice is never deleted. As long as it was not sent and no money came in, you cancel it with a reason: the number stays in the list for the accountant, and the order can get a new invoice. After that, ask the accountant (credit note). A payment that was typed wrong is cancelled in the same way.

The invoice also keeps the name, address and GST number of the shop from that day. New settings change only new invoices.

## Why one bill in four did not add up

The usual way: round and print the taxes, and calculate the total in a second way, for example 5 % on everything. `python tests/paisa_run.py` does this for 10,000 invented orders: in 2,556 of them the printed total does not fit to the printed numbers, mostly by 1 paisa (2,382 bills), sometimes by 2 (166) or 3 (8).

The repair has three parts: count in whole paise, round every tax only once, and make the total from exactly the numbers that are printed. Then it must fit, and it does, in all 10,000. How your country, your client or his other software rounds is a question for the accountant.

## Make it your own

Keep one clean copy of this folder for each client. Change:

- `client.toml`: name, address, state, `gst`, the GST number, and the letters in front of the number.
- `items.csv`: for every product the HSN code and the rate. `above` and `rate_above` are for goods whose rate depends on the price of one piece. In our sample: 5 %, and 18 % above ₹2,500 for one piece of clothing (as of December 2026). Leave the two fields empty if you do not need them. The program accepts codes of 4, 6 or 8 digits; how many you need depends on the turnover (4 up to ₹5 crore, 6 above).
- `practice.py`: a real old bill of the client, without names.

Save the files, stop the desk (Ctrl+C) and start it again: the settings are read at the start. Then delete `shop.db` and `outbox`, and let the client's accountant look at one sample of each kind before you start.

## Connect a mailbox

Make a new Gmail address for tests, turn on 2-Step Verification, make an app password at myaccount.google.com/apppasswords, copy `secrets.toml.example` to `secrets.toml` and fill it in. Never upload this file.

## What it does not do

- It is no tax advice and sends nothing to the government. It does not file a return.
- No e-invoice (IRN and QR code). Businesses whose turnover was above ₹5 crore in any year since 2017-18 need it for sales to other businesses.
- No credit note. If goods come back, or a mistake is found after the customer or the return already has the invoice, ask the accountant.
- It does not sign. Rule 46 asks for a signature or a digital signature, with an exception for electronic invoices. Ask the accountant how your client should do it.
- It prints only the "Original for recipient". Goods need more copies (rule 48).
- It cannot write down money that comes before the invoice, for example half of the amount with the order. That needs another paper.
- The place of supply is the state where the goods go. Orders that are paid by one and delivered to another are a special case.
- It finds typing mistakes in a GST number, but it does not know whether the number is alive. Look it up on gst.gov.in.
- No exports, no reverse charge, no cess.
- The desk has no login. Keep it on your own computer, and copy `shop.db` to another disk every day.

## Sources (read on 30 December 2026)

Rule 46 of the CGST Rules (what stands on a tax invoice), rules 48 and 49, sections 24, 31 and 32 of the CGST Act, notification 78/2020 (digits of the HSN code), notification 9/2025 Central Tax (Rate) (clothing). Rules change: check them again.

## Test

`pip install pytest` and `pytest -q`. MIT licence for the code, SIL Open Font License for the fonts. All people, numbers and prices are invented.
