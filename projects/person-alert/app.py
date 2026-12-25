"""Person alert: phone camera → YOLO → Telegram photo.  Run:  streamlit run app.py"""
from datetime import datetime

import cv2
import streamlit as st

from alert import send_photo
from detector import Cooldown, find_people, to_jpg

st.set_page_config(page_title="Person Alert", page_icon="📷")
st.title("📷 Person Alert")
try:
    TOKEN, CHAT_ID = st.secrets["BOT_TOKEN"], st.secrets["CHAT_ID"]
except (KeyError, FileNotFoundError):
    st.error("Create .streamlit/secrets.toml first (see the README).")
    st.stop()

url = st.text_input("Camera URL (IP Webcam app)", "http://192.168.1.5:8080/video")
conf = st.slider("Confidence", 0.3, 0.9, 0.5, 0.05)
gap = st.slider("Seconds between alerts", 10, 300, 60, 10)
run = st.toggle("Start watching")

view, log = st.empty(), st.container()
if "cool" not in st.session_state or st.session_state.cool.seconds != gap:
    st.session_state.cool = Cooldown(gap)

if run:
    cam = cv2.VideoCapture(url)
    cam.set(cv2.CAP_PROP_BUFFERSIZE, 1)     # keep only the newest frame, so the view never lags
    if not cam.isOpened():
        st.error("Cannot open the camera URL. Check the IP and the Wi-Fi.")
        st.stop()
    while run and cam.isOpened():
        ok, frame = cam.read()
        if not ok:
            st.error("No picture from the camera. Check the URL and the Wi-Fi.")
            break
        boxed, people = find_people(frame, conf)
        view.image(boxed, channels="BGR")
        if people and st.session_state.cool.ready():
            when = datetime.now().strftime("%d %b, %I:%M:%S %p")
            text = f"🚨 Person detected ({people}) — {when}"
            sent = send_photo(TOKEN, CHAT_ID, to_jpg(boxed), text)
            status = "sent ✅" if sent else "failed ❌"
            log.write(f"{when} — {people} person(s) — alert {status}")
    cam.release()
