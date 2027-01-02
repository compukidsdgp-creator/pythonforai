# Lead desk: answer every enquiry at once

Part 1 of the series "Business automation for freelancers". An invented clothing shop gets a form that saves each enquiry, answers at once, lets a free AI model sort the enquiries, and reminds the owner every morning.

```
form.py  ->  1 save  ->  2 instant reply  ->  3 AI sorts in the background  ->  board.py and remind.py
```

## Build it with the video

The folder `build_it` is the small version that you type yourself: my_form.py and my_board.py. You need Python 3.12, VS Code and Ollama (model `gemma4:e2b`). Start with `start_here.bat` (Windows) or `sh start_here.sh`; the file of every step is in `build_it/steps`.

```
streamlit run my_form.py      # your form, steps 1 to 4
python practice.py             # invented enquiries
streamlit run my_board.py     # your board, steps 5 and 6, in a second terminal
python check_me.py             # 7 checks, the last one is the challenge
```

The rest of this page is about the bigger version in this folder.

## Try it (no email account needed)

You need Python 3.11 or newer and [Ollama](https://ollama.com). The AI model is a download of 3.3 GB.

```
pip install -r requirements.txt
ollama pull qwen3.5:4b
python practice.py
streamlit run board.py --server.port 8502 --server.address localhost
```

`practice.py` puts 30 invented enquiries into `shop.db`. The board sorts them in the background, one after the other. In a second terminal, open the form: `streamlit run form.py`. Without `secrets.toml` no mail is sent. Every mail is written into the folder `outbox`, so you can read it.

## Show it to a client: a link for the phone

The form runs on your computer, so a phone outside cannot open it yet. [cloudflared](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/downloads/) gives you a free link for a test, without an account:

```
cloudflared tunnel --url http://localhost:8501
```

It shows an address that ends in `trycloudflare.com`. Send it with `/?from=whatsapp` at the end. The link works only while both windows are open, it changes every time, and Cloudflare says it is for testing only. Share the form (8501), never the board (8502).

## A new client is one file

`client.toml` holds the name of the shop, the example in the form, the instant reply, and the two words that tell the AI what the shop sells. Change it and start the programs again. Keep one folder with its own `client.toml` and `shop.db` for each client.

## Real emails

1. Turn on 2-Step Verification in the Google account of the shop, then create an app password at myaccount.google.com/apppasswords. Google advises app passwords only for programs that cannot use "Sign in with Google". This small program cannot.
2. Copy `secrets.toml.example` to `secrets.toml` and fill it in. Never upload this file.
3. Gmail allows up to 500 mails a day.

## One form, many links

`?from=instagram`, `?from=whatsapp`, `?from=google` or `?from=shop` at the end of the address. The board shows where the enquiries come from.

## Every morning

`python remind.py` sends one mail to the owner with today's follow-ups: hot today, warm after 2 days, cold after 7 days. Nobody else gets a mail. It does not start by itself. Set it up once, with the full paths of your own computer:

- Windows: `schtasks /create /tn "Lead desk" /sc daily /st 09:00 /tr "C:\path\to\python.exe C:\path\to\lead-desk\remind.py"`
- Mac, Linux: `crontab -e`, then `0 9 * * * /path/to/python3 /path/to/lead-desk/remind.py`

The computer must be on at that time.

## Rules in this project

- The instant reply is a fixed text that the owner has read once. No AI writes to a customer.
- It never repeats the message from the form, only a first name of letters. One address gets at most 3 instant replies a day, all together 200 (`PER_PERSON` and `PER_DAY` in `leads.py`). This makes your form a poor tool for spam. It is not a full protection: a public form also needs a CAPTCHA.
- The reply goes only to the address typed in this enquiry. Who types a known phone number with another email or another first name gets a card of his own.
- The customer gives permission, and the words are saved with the date.
- A person's choice always wins over the AI. If the AI is off, new enquiries simply stay on top.
- The same person with the same words on the same day is one enquiry, also after a double click.
- A reply that did not go out is shown on the board, and is not repeated by itself.
- The board shows customer data and has no login yet, so it refuses to start without `--server.address localhost`.

## Where to run it

On the shop's computer for now. The form then opens in the same Wi-Fi, not on the whole internet, and only while the computer is on. For customers outside, for example from Instagram, the form needs hosting where files stay, with https. Do not put it on the free Streamlit Community Cloud: files there, also `shop.db`, can be deleted at any time.

## What we measured (29 December 2026, computer with 4 processor cores, no graphics card)

| | Result |
|---|---|
| Click to mail, reply first | 0.05 to 0.1 seconds, 3 tries |
| Click to mail, AI first | 3.4 to 3.6 seconds, 3 tries with the same text |
| AI (qwen3.5:4b) sorts 30 invented enquiries | 25 as we would, all 10 hot ones found, about 9 seconds each |
| Double click | one enquiry, one mail |

The mail server was on the same computer. A real mail needs some more seconds to arrive. We wrote the 30 enquiries and the right answers ourselves, so real ones can be harder. The record is in `tests/real_run.json`.

`shop.py` is the same file in every project of the series. To let two parts use one file, set `SHOP_DB` to its path in every terminal before you start a program.
