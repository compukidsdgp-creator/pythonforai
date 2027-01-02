# Phone Distraction Detector: webcam → YOLO → Telegram nudge

## Build it yourself: the kit of the video
The folder [`build_it`](build_it) is for beginners: you type one file, 23 lines, step by step. No account, no key, and no camera at the beginning.
```
python my_focus.py      # your program: the camera, the phone, the seconds, the message
python camera.py        # which cameras does this computer have?
python check_me.py      # is it right? Two minutes of invented study in a few seconds
```
Start with `build_it/READ_ME_FIRST.txt`. Below is the larger version with a dashboard and a focus score.

Study in front of your laptop. If you use your phone for too long, that same phone gets a Telegram message: "Put me down!"
At the end you see a focus score, your phone time and how many times you picked it up.
Free tools only: Python, Ultralytics YOLO (`yolo26s`), OpenCV, Streamlit, and your own Telegram bot.

## Run it
1. `pip install -r requirements.txt`
2. Telegram: open **@BotFather** → `/newbot` → copy the token. Send your bot any message, then open
   `https://api.telegram.org/bot<TOKEN>/getUpdates` and copy `"chat":{"id": …}`.
3. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and fill in both values.
4. `streamlit run app.py` → switch on **Start study session**. Switch it off to see your report.

It uses your laptop's own webcam, so run it on your laptop, not on Streamlit Cloud.

## How it decides
- YOLO looks for two things in each frame: a person (class 0) and a cell phone (class 67).
- The phone counts only if the centre of its box is inside a person's box.
- The model can miss a phone for a moment, so the timer waits 2 seconds before it ends a session.

We tested the models on COCO val2017 photos with one large person, similar to a webcam view (confidence 0.35):

| Model | Phone found (76 photos with a phone) | False alarms (300 photos without one) |
|---|---|---|
| `yolo26n` (nano) | 61% | 0% |
| `yolo26s` (small, used here) | 79% | 0.7% |
| `yolo26m` (medium, slower) | 83% | 0.7% |

It can be wrong: a phone lying in front of you may count, and a phone hidden by your hand may not.

## Automatic tests (GitHub Actions)
`.github/workflows/check.yml` runs the tests on every push to `main`, then messages you on Telegram.
Add `BOT_TOKEN` and `CHAT_ID` in **Settings → Secrets and variables → Actions**. Run them yourself with `pip install pytest`, then `pytest -q`.

## Use it responsibly
Use it on yourself, or with the clear agreement of the person in front of the camera. It is a study helper, not a tool for watching people.
Video is checked on your laptop and is not saved or sent. Only the text message goes to Telegram.

## Licence
This project uses Ultralytics YOLO, which is AGPL-3.0, so this repo is AGPL-3.0 too.
