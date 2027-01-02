# Person Alert — phone camera → YOLO → Telegram photo

## Build it yourself: the kit of the video
The folder [`build_it`](build_it) is for beginners: you type one file, 24 lines, step by step. No account, no key, and no camera at the beginning.
```
python my_guard.py          # your program: the camera, the person, the photo, the message
python practice_camera.py   # plays an old phone that sends its picture through the network
python check_me.py          # is it right? An invented door with two visits and a dog
```
Start with `build_it/READ_ME_FIRST.txt`. Below is the larger version with a dashboard.

Turn an old Android phone into a camera that sends a photo to your Telegram the moment a person is seen.
Free tools only: Python, Ultralytics YOLO (`yolo26n`), OpenCV, Streamlit, and your own Telegram bot.

## Run it
1. `pip install -r requirements.txt`
2. Telegram: open **@BotFather** → `/newbot` → copy the token. Send your bot any message, then open
   `https://api.telegram.org/bot<TOKEN>/getUpdates` and copy `"chat":{"id": …}`.
3. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and fill in both values.
4. Phone: install **IP Webcam** (Android) → *Start server*. Phone and laptop on the same Wi-Fi.
   In IP Webcam, set a login and password (Local broadcasting), then use `http://user:pass@<phone IP>:8080/video`,
   so nobody else on the Wi-Fi can watch the stream.
5. `streamlit run app.py` → paste `http://<phone IP>:8080/video` → **Start watching**.

## Automatic tests + Telegram message (GitHub Actions)
`.github/workflows/check.yml` runs the tests on every push to `main`, then messages you on Telegram.
Add two repository secrets first: **Settings → Secrets and variables → Actions → New repository secret** →
`BOT_TOKEN` and `CHAT_ID`. Run the tests yourself with `pytest -q`.

## Use it responsibly
Point the camera only at your own space. Tell the people who live or work there. Never hide the camera, never point it at bathrooms or someone else's room, and never film strangers or neighbours.
The photos travel through Telegram's servers, so keep that in mind.

## Licence
This project uses Ultralytics YOLO, which is AGPL-3.0, so this repo is AGPL-3.0 too.
