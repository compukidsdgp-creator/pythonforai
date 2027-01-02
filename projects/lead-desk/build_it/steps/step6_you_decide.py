import csv
import streamlit as st
import ai

st.title("Who comes first?")
people = list(csv.reader(open("enquiries.csv", encoding="utf-8")))

for heat in ["hot", "warm", "cold"]:
    st.header(heat)
    for name, need in people:
        if ai.sort(need) == heat:
            st.write(f"**{name}**: {need}")
            if heat != "hot" and st.button("This is hot", key=need):
                ai.decide(need, "hot")
                st.rerun()
