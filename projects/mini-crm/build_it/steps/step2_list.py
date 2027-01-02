import sqlite3
import streamlit as st

db = sqlite3.connect("diary.db")
db.execute("CREATE TABLE IF NOT EXISTS orders (name, what, step, day)")

st.title("My customers")
name = st.text_input("Name")
what = st.text_input("What do they want?")
if st.button("Save"):
    db.execute("INSERT INTO orders (name, what) VALUES (?, ?)", (name, what))
    db.commit()

for name, what in db.execute("SELECT name, what FROM orders"):
    st.write(f"**{name}**: {what}")
