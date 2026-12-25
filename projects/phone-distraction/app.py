"""Phone Distraction Detector: webcam → YOLO → timer → Telegram nudge.  Run:  streamlit run app.py"""
import time

import cv2
import streamlit as st

from detector import look
from nudge import send_text
from timer import PhoneTimer

st.set_page_config(page_title="Phone Distraction Detector", page_icon="📵")
st.title("📵 Phone Distraction Detector")
try:
    TOKEN, CHAT_ID = st.secrets["BOT_TOKEN"], st.secrets["CHAT_ID"]
except (KeyError, FileNotFoundError):
    st.error("Create .streamlit/secrets.toml first (see the README).")
    st.stop()

limit = st.slider("Nudge me after (seconds)", 5, 60, 10, 5)
run = st.toggle("Start study session")

state = st.session_state
if run and not state.get("running"):              # a new session starts with a clean timer
    state.timer, state.began, state.ended = PhoneTimer(limit), time.time(), None
state.running = run

col1, col2, col3 = st.columns(3)
focus_box, phone_box, pick_box = col1.empty(), col2.empty(), col3.empty()
view = st.empty()


def show(timer, elapsed):
    focus = 100 if elapsed <= 0 else max(0, round(100 * (1 - timer.total / elapsed)))
    focus_box.metric("Focus score", f"{focus}%")
    phone_box.metric("Phone time", f"{int(timer.total // 60)}m {int(timer.total % 60)}s")
    pick_box.metric("Pickups", timer.pickups)


if run:
    timer = state.timer
    timer.limit = limit
    cam = cv2.VideoCapture(0)                     # 0 = the laptop's own webcam
    if not cam.isOpened():
        st.error("Cannot open the webcam. Close other apps that use it.")
        st.stop()
    try:
        while True:
            ok, frame = cam.read()
            if not ok:
                st.error("No picture from the webcam.")
                break
            boxed, phone = look(frame)
            now = time.time()
            if timer.update(phone, now):
                if not send_text(TOKEN, CHAT_ID, f"📵 Put me down! {limit} seconds on the phone. Back to study."):
                    st.toast("Telegram message failed. Check the token and the internet.")
                timer.last_seen = time.time()     # time spent sending must not end the session
            state.ended = now
            view.image(boxed, channels="BGR")
            show(timer, now - state.began)
    finally:
        cam.release()                             # also runs when you switch the toggle off
elif state.get("ended"):                          # there was a session with a working webcam
    timer = state.timer
    timer.stop()
    show(timer, state.ended - state.began)
    st.subheader("Your phone sessions")
    if timer.sessions:
        st.bar_chart({"Seconds on phone": [round(s, 1) for _, s in timer.sessions]})
    else:
        st.success("No phone at all. Great session!")
