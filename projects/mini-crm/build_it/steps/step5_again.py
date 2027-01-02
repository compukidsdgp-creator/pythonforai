import sqlite3
import streamlit as st

db = sqlite3.connect("diary.db")
db.execute("CREATE TABLE IF NOT EXISTS orders (name, what, step, day)")

st.title("My customers")
name = st.text_input("Name")
what = st.text_input("What do they want?")
step = st.text_input("Next step")
day = st.date_input("On which day?", value=None)
if st.button("Save"):
    if step and day:
        db.execute("INSERT INTO orders VALUES (?, ?, ?, ?)", (name, what, step, str(day)))
        db.commit()
    else:
        st.error("What is the next step, and on which day?")

st.header("Today")
TODAY = "day IS NULL OR day <= date('now', 'localtime')"
rows = db.execute("SELECT rowid, name, what, step FROM orders WHERE " + TODAY)
for rowid, name, what, step in rows:
    st.write(f"**{name}**, {what} → {step}")
    if st.button("Again in 2 days", key=rowid):
        db.execute("UPDATE orders SET day = date('now', 'localtime', '+2 days') "
                   "WHERE rowid = ?", (rowid,))
        db.commit()
        st.rerun()
