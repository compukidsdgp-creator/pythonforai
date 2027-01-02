# WhatsApp desk: a business bot, the official way

Part 3 of the series "Business automation for freelancers". A customer writes to the invented clothing shop on WhatsApp. An AI on your own computer picks one of the answers that the owner wrote, or calls a person. It never writes to a customer itself.

## Build it with the video

The folder `build_it` is the small version that you type yourself: my_bot.py. You need Python 3.12, VS Code and Ollama (model `gemma4:e2b`). Start with `start_here.bat` (Windows) or `sh start_here.sh`; the file of every step is in `build_it/steps`.

```
python practice_chat.py        # talk to your bot, no Meta account
python check_me.py             # 7 checks, the last one is the challenge
python whatsapp.py             # the official door, needs a Meta account (see READ_ME_FIRST.txt)
```

The rest of this page is about the bigger version in this folder.

## Try it without Meta, free

You need Python 3.11 or newer and [Ollama](https://ollama.com) with `ollama pull qwen3.5:4b` (3.3 GB).

```
pip install -r requirements.txt
python practice.py
```

See the same chats on the desk, in a second terminal in this folder:

```
set SHOP_DB=practice.db
streamlit run desk.py --server.address localhost
```

In PowerShell the first line is `$env:SHOP_DB="practice.db"`, on Mac and Linux `export SHOP_DB=practice.db`. Click once on the page, or the browser keeps the bell silent. Does every question go to a person? Then Ollama is not running.

You are the customer. Your words go through the same code as a real message, but nothing leaves your computer. Without Ollama every question goes to a person.

Your own answers: edit `answers.md`. A line with `##` is the title, the text below it is sent word for word. The first answer in 24 hours also says "This is an automatic answer. Write PERSON to reach a human."
When a person is called, a real chat is closed for the bot until you press "Finished". In practice the next line simply starts with a new customer.

## Make it your own

Keep one clean copy of this folder for each client. Change two files and start the programs again: `client.toml` (the name, and what kind of business it is) and `answers.md` (the answers in the owner's words). Then ask twenty questions with `practice.py` and read each answer together with the owner.

## Why the official way?

Tools that connect by scanning a QR code with your normal WhatsApp use an unofficial door. WhatsApp's terms do not allow automated messages there, and a number can be banned. This project uses only Meta's WhatsApp Cloud API.

## What does Meta charge? (checked on 29 December 2026, India, before tax)

| Message | Price |
|---|---|
| A customer writes to you | free |
| Your reply within 24 hours, by the bot or a person | the first 1,000 a month for each number are free, then 0.115 rupees each |
| A template such as "your order is on the way" | 0.115 rupees |
| A template with advertising | 0.8631 rupees |

Until 30 September 2026 all replies within 24 hours were free. Many older videos and articles still say so. Prices can change at the start of a quarter: look at [Meta's price page](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing) before you plan.
Without a payment method Meta stops your replies when the free ones are used up. The bot stops at 900 a month (`MONTH_CAP`), with every automatic word. After that each chat waits for a person, and STOP still works, only without a confirmation. The bot counts every reply that it sends, Meta counts the delivered ones.

## Meta's rules that this project follows

- **24 hours.** Free text only within 24 hours after the customer's last message. After that only a template that Meta has approved. This project sends no templates.
- **A way to a person.** The first answer in 24 hours says "Write PERSON to reach a human".
- **STOP** is respected, for the bot and for the person at the desk.
- **No general chatbot.** Since 15 January 2026 Meta does not allow a general AI assistant on the business platform. A bot that answers about your own shop is allowed.

## Connect a real test number

1. Make an app at [developers.facebook.com](https://developers.facebook.com) with the use case "Connect with customers through WhatsApp". Meta gives you a test number. It can write to up to 5 numbers that you add.
2. Set the four secrets in the terminal, never in the code: `WA_TOKEN` (access token), `WA_PHONE_ID` (phone number ID), `WA_APP_SECRET` (app secret), `WA_VERIFY` (any word that you invent). Windows command prompt: `set WA_VERIFY=...`, PowerShell: `$env:WA_VERIFY="..."`, Mac and Linux: `export WA_VERIFY=...`
3. Start the bot: `uvicorn server:app --port 8000 --no-access-log` (the last part keeps your `WA_VERIFY` word out of the log)
4. Meta needs an https address. For a test: `cloudflared tunnel --url http://localhost:8000`
5. In the app, under WhatsApp, Configuration: the address with `/webhook` at the end, and your `WA_VERIFY` word. Then subscribe to `messages`.

The first token of Meta runs out quickly. For daily use make a system user token. For a real shop the computer must be on all the time, and you need your own business number.

We tested the whole way with messages in Meta's published format. We have not connected a real business number.

## The desk

```
streamlit run desk.py --server.address localhost
```

The page looks for new chats every 5 seconds. A chat that needs a person comes to the top, and a bell rings while the page is open. Click once on the page after you open it, because browsers play no sound before that.
To answer from here, the desk needs the same four secrets in its own terminal window. Without them it only shows the chats. Pictures and voice messages are not shown yet: ask the customer to tell you in words. While a person talks, the bot keeps quiet, until you press "Finished".
Do you have the mini CRM of part 2? Set `SHOP_DB` to one file for both programs: each chat that needs a person is a new enquiry there.

## How good is the picking?

Measured on 29 December 2026 with qwen3.5:4b on a computer with 4 processor cores and no graphics card: 40 invented messages in English and in Hindi with English letters, the right answer written down before the AI saw them.

- 37 were right, in about 6 seconds each.
- 1 question went to a person although an answer was there.
- 2 got the wrong answer. "The kurta I got yesterday is torn" got the exchange rules, and so did a wish for the money back.

Because of these two, a list of words (`TROUBLE` in `bot.py`) now calls a person before the AI is asked. The list was made after the test, so we give no new number. Read the chats in the first weeks and add your own words.

## Safe by design

- Every message from Meta is checked with its signature. Without the right one it is refused.
- A mistake in `answers.md` or a stopped AI never loses a customer: a person gets the chat.
- A message is saved first and answered later. If Meta sends it twice, it is answered once.
- After a crash nobody gets an answer twice: a chat that was cut in the middle goes to a person.
- 12 bot answers in one chat and day, then a person. So two bots cannot talk forever.
- Somebody with a WhatsApp username may come without a phone number. The bot uses Meta's user ID then.

Tests: `pip install pytest httpx`, then `pytest`. `shop.py` is the same file in every project of the series.
