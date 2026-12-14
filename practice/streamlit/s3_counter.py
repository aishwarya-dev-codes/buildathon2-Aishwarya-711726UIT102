"""
🔴 HARD · Exercise S3: Counter with reset
Task: two buttons, +1 and Reset. The count must NOT reset by itself when you click.

1. Copy the code from 03-PRACTICE.md, Exercise S3, below this box, and read "How it works".
2. Run it (terminal in the practice/streamlit folder):
       streamlit run s3_counter.py
3. "Your turn": add the -1 button from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
# Put the code from the guide here (start with: import streamlit as st).

import streamlit as st

# TODO 1: Initialize the count
if "count" not in st.session_state:
    st.session_state.count = 0

st.title("🔢 Counter App")

# TODO 2: Display the current count
st.metric("Current Count", st.session_state.count)

# Create three columns for buttons
col1, col2, col3 = st.columns(3)

# TODO 3: Add +1 button
if col1.button("+1"):
    st.session_state.count += 1

# TODO 4: Add -1 button
if col2.button("-1"):
    st.session_state.count -= 1

# TODO 5: Add Reset button
if col3.button("Reset"):
    st.session_state.count = 0
