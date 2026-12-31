# My expenses: a Python app, built only on a phone

About 16 lines of Python with [Streamlit](https://streamlit.io): type what you bought and how much, and see the total, a bar chart and a warning above your limit.

## Build it on your phone
1. Open the App Pad in Chrome: `pythonforai.in/pad` (no account, nothing to install).
2. Type the steps from the folder `steps`, press **▶ Run** after each one.
3. Press **✓ Check**. It tests your own app, seven points. The seventh is your challenge.

## Put it on the internet
You need a free GitHub account and a free Streamlit Community Cloud account.
1. On github.com make a new public repository with two files: `app.py` (your code) and `requirements.txt` with the one word `streamlit`.
2. On share.streamlit.io choose **Create app**, pick the repository, main file `app.py`, then **Deploy**.

## On a computer
```
pip install -r requirements.txt
streamlit run app.py
python check_me.py app.py
```

## Good to know
- The entries live only while the page is open. A free cloud app starts again from zero after a pause, and files written there are not kept. For lasting data you need a database, or the phone app from our JavaScript lesson, which keeps its entries on the phone.
- Everybody who opens your link sees an own, empty list.

Tests: `pytest -q`. Licence: MIT
