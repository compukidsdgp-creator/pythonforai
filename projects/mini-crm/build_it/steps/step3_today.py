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
    db.execute("INSERT INTO orders VALUES (?, ?, ?, ?)", (name, what, step, day and str(day)))
    db.commit()

st.header("Today")
TODAY = "day <= date('now', 'localtime')"
rows = db.execute("SELECT name, what, step FROM orders WHERE " + TODAY)
for name, what, step in rows:
    st.write(f"**{name}**, {what} → {step}")
