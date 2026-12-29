# Lead desk: answer every enquiry at once

Part 1 of the series "Business automation for freelancers". An invented clothing shop gets a form that saves each enquiry, answers at once, lets a free AI model sort the enquiries, and reminds the owner every morning.

```
form.py  ->  1 save  ->  2 instant reply  ->  3 AI sorts in the background  ->  board.py and remind.py
```

## Try it (no email account needed)

You need Python 3.11 or newer and [Ollama](https://ollama.com). The AI model is a download of 3.3 GB.

```
pip install -r requirements.txt
ollama pull qwen3.5:4b
python practice.py
streamlit run board.py --server.port 8502 --server.address localhost
```

`practice.py` puts 30 invented enquiries into `shop.db`. The board sorts them in the background, one after the other. In a second terminal, open the form: `streamlit run form.py`. Without `secrets.toml` no mail is sent. Every mail is written into the folder `outbox`, so you can read it.

## Real emails

1. Turn on 2-Step Verification in the Google account of the shop, then create an app password at myaccount.google.com/apppasswords. Google advises app passwords only for programs that cannot use "Sign in with Google". This small program cannot.
2. Copy `secrets.toml.example` to `secrets.toml` and fill it in. Never upload this file.
3. Gmail allows up to 500 mails a day.

## One form, many links

`?from=instagram`, `?from=whatsapp`, `?from=google` or `?from=shop` at the end of the address. The board shows where the enquiries come from.

## Every morning

`python remind.py` sends one mail to the owner with today's follow-ups: hot today, warm after 2 days, cold after 7 days. Nobody else gets a mail. Start it with Task Scheduler (Windows) or cron (Mac, Linux).

## Rules in this project

- The instant reply is a fixed text that the owner has read once. No AI writes to a customer.
- It never repeats what was typed into the form, and one address gets at most 3 mails a day. So nobody can send spam through your form.
- The customer gives permission, and the words are saved with the date.
- A person's choice always wins over the AI. If the AI is off, new enquiries simply stay on top.
- The same person with the same words on the same day is one enquiry, also after a double click.
- The board shows customer data and has no login yet, so it opens only on your own computer.

## Where to run it

On the shop's computer for now. The form then opens in the same Wi-Fi, not on the whole internet. Do not put it on the free Streamlit Community Cloud: files there, also `shop.db`, can be deleted at any time.

## What we measured (29 December 2026, computer with 4 processor cores, no graphics card)

| | Result |
|---|---|
| Click to mail, reply first | 0.05 to 0.1 seconds, 3 tries |
| Click to mail, AI first | 3.4 to 3.6 seconds, 3 tries with the same text |
| AI (qwen3.5:4b) sorts 30 invented enquiries | 25 as we would, all 10 hot ones found, about 9 seconds each |
| Double click | one enquiry, one mail |

The mail server was on the same computer. A real mail needs some more seconds to arrive. We wrote the 30 enquiries and the right answers ourselves, so real ones can be harder. The record is in `tests/real_run.json`.

`shop.py` is the same file in every project of the series.
