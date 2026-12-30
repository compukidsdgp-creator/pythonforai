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

**Together with part 5:** both programs use the same tables. Set `SHOP_DB` to one file for both (Windows: `set SHOP_DB=C:\shop\shop.db`, Mac and Linux: `export SHOP_DB=~/shop/shop.db`), and every order of the quotation desk appears here. `client.toml` is then read from the folder of this file, if there is one, so put the lines of both programs into it.

## The five steps, and why this order

1. **Read the order.** Nothing is typed again, so nothing can be typed wrong.
2. **What may this shop write?** `gst = "regular"`: tax invoice. `"composition"`: bill of supply. `"no"`: a bill without tax, because a shop that is not registered must not collect GST (section 32 of the CGST Act).
3. **Count the tax** in whole paise, with the rates of `items.csv`, once for each rate.
4. **Give the next number and lock.** Number and invoice are saved together or not at all, so there is no gap. In April the count starts again.
5. **Write down the money.** Every payment gets a receipt with its own number, never more than the open rest, and one UPI reference only once.

A wrong invoice is never deleted. You cancel it with a reason: the number stays in the list for the accountant, and the order can get a new invoice.

## The two paise

The usual way is to round the tax of every line, and to calculate the total from the sum. `python tests/paisa_run.py` does this for 10,000 invented orders: in 2,556 of them the lines do not add up to the total. The difference is 1 to 3 paise. With whole paise and one rounding for each rate it is 0 of 10,000. (Rounding every line is allowed too, but then the total must be the sum of these rounded lines.)

## Make it your own

Keep one clean copy of this folder for each client. Change:

- `client.toml`: name, address, state, `gst`, the GST number, and the letters in front of the number.
- `items.csv`: for every product the HSN code and the rate. `above` and `rate_above` are for goods whose rate depends on the price of one piece. In our sample: 5 %, and 18 % above ₹2,500 for one piece of clothing (as of December 2026). Delivery has its own line. Leave the two fields empty if you do not need them.
- `practice.py`: a real old bill of the client, without names.

Then delete `shop.db` and `outbox`, and let the client's accountant look at one sample of each kind before you start.

## Connect a mailbox

Make a new Gmail address for tests, turn on 2-Step Verification, make an app password at myaccount.google.com/apppasswords, copy `secrets.toml.example` to `secrets.toml` and fill it in. Never upload this file.

## What it does not do

- It is no tax advice and sends nothing to the government. It does not file a return.
- No e-invoice (IRN and QR code). Businesses with a turnover above ₹5 crore need it.
- No credit note. If goods come back, or a mistake is found after the customer or the return already has the invoice, ask the accountant.
- It does not sign. Print the invoice and sign it, or add a digital signature.
- It finds typing mistakes in a GST number, but it does not know whether the number is alive. Look it up on gst.gov.in.
- No exports, no reverse charge, no cess.
- The desk has no login. Keep it on your own computer, and copy `shop.db` to another disk every day.

## Sources (read on 30 December 2026)

Rule 46 of the CGST Rules (what stands on a tax invoice), sections 31 and 32 of the CGST Act, notification 78/2020 (digits of the HSN code), notification 9/2025 Central Tax (Rate) (clothing). Rules change: check them again.

## Test

`pip install pytest` and `pytest -q`. MIT licence for the code, SIL Open Font License for the fonts. All people, numbers and prices are invented.
