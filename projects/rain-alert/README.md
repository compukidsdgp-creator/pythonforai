# Rain Alert: Open-Meteo → GitHub Actions → Telegram

## Build it yourself: the kit of the video
The folder [`build_it`](build_it) is for beginners: you type one file, 20 lines, step by step. No account and no key until the last step.
```
python my_rain.py       # your program: the city, the hours, the message
python check_me.py      # is it right? It brings an invented sky
```
Start with `build_it/READ_ME_FIRST.txt`. Below is the larger version with a dashboard.

Every morning GitHub checks the forecast for your city. If rain is likely in the next 12 hours, your Telegram bot tells you when.
Your laptop can stay off. There is also a small Streamlit dashboard.
Free tools only: Python, the Open-Meteo weather API (no key), GitHub Actions and your own Telegram bot.

## Get the morning alert
1. Copy this repo to your own GitHub account. If you fork it, open the **Actions** tab and enable the workflows.
2. Telegram: open **@BotFather** → `/newbot` → copy the token. Send your bot any message, then open
   `https://api.telegram.org/bot<TOKEN>/getUpdates` and copy `"chat":{"id": …}`.
3. In your repo: **Settings → Secrets and variables → Actions** → add `BOT_TOKEN` and `CHAT_ID`.
4. Change `CITY` in `.github/workflows/rain.yml`.
5. **Actions → Morning rain check → Run workflow** to test it. You get a message even if no rain is likely. If not, check the log.

GitHub can start a scheduled run hours late (for an exact time see [night-shift](../night-shift)), and it pauses schedules in a public repo after 60 days without activity.

## Run the dashboard
`pip install -r requirements.txt`, then `streamlit run app.py`. It needs no secrets, so you can also deploy it on Streamlit Community Cloud.

## How it decides
- Rain is "likely" when the chance is 60% or more in an hour. Rainy hours next to each other become one period.
- Open-Meteo gives the chance for the hour *before* each time, so the 3 PM value means 2 PM to 3 PM.
- `timezone=auto` gives times in the city's own time zone. Without it, they are in GMT.

- Forecast hours follow GMT. India is 5 hours 30 minutes ahead, so the times shown can be up to half an hour off.

A forecast is a chance, not a promise.

## Tests
`pip install pytest`, then `pytest -q`. The tests need no internet.

## Credits and licence
Weather data by [Open-Meteo.com](https://open-meteo.com/), CC BY 4.0. The free service is for non-commercial use, under 10,000 calls a day. Code: MIT licence.
