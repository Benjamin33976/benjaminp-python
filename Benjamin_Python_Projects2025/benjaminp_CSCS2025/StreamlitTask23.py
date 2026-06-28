import streamlit as sl

if "start" not in sl.session_state:
    sl.session_state.start = 0

start = 1

sl.write(f"Count is {sl.session_state.start}")

if sl.button("Add"):
    sl.session_state.start += 1

if sl.button("Subract"):
    sl.session_state.start -= 1

