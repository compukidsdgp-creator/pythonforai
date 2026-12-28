"""UPI Shield: check a QR code before you pay, and a payment before you give the goods.   streamlit run app.py"""
import streamlit as st

from money_check import check, load
from qr_check import explain, read_qr

SHOW = {"red": st.error, "yellow": st.warning, "green": st.success, "grey": st.info}

st.set_page_config(page_title="UPI Shield", page_icon="🛡️")
st.title("🛡️ UPI Shield")
st.caption("Runs on your own laptop. No picture, statement or number is sent anywhere.")
qr, shop, money = st.tabs(["Check a QR code", "Is it my own QR?", "Did the money come?"])


def picture(place, key):
    file = place.file_uploader("Photo or screenshot of the QR code", type=["png", "jpg", "jpeg"], key=key)
    if not file:
        return None
    place.image(file, width=220)
    return read_qr(file.getvalue())


def answer(place, colour, headline, facts=()):
    with place:
        SHOW[colour](f"**{headline}**")
        for fact in facts:
            st.write("•", fact)


text = picture(qr, "a")
if text is not None:
    answer(qr, *explain(text))

mine = shop.text_input("Your own UPI ID")
text = picture(shop, "b")
if text is not None and mine:
    answer(shop, *explain(text, mine))

file = money.file_uploader("Your bank statement (CSV)", type="csv")
utr = money.text_input("UPI reference number on the screenshot (12 digits)")
amount = money.number_input("Amount in rupees", min_value=1.0, value=500.0)
if file and utr:
    try:
        answer(money, *check(load(file), utr, amount))
    except ValueError as problem:
        money.warning(str(problem))

st.divider()
st.write("Lost money? Call **1930** at once, then report on **cybercrime.gov.in** and tell your bank.")
