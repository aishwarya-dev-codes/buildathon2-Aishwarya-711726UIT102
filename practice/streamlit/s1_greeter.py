"""
🟢 EASY · Exercise S1: Greeter
Task: a name box + a language dropdown (English / Tamil / Hindi).
      The button shows a greeting in the chosen language.

1. TYPE the code from 03-PRACTICE.md, Exercise S1, below this box. Typing it (not pasting) is how you learn.
2. Run it (terminal in the practice/streamlit folder):
       streamlit run s1_greeter.py
3. "Your turn": make the change from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
# Type the code from the guide here (start with: import streamlit as st).


import streamlit as st

# TODO 1: Display the application title
st.title("👋 Greeter")

# TODO 2: Create a dictionary for greetings
greetings = {
    "English": "Hello",
    "Tamil": "Vanakkam",
    "Hindi": "Namaste",
    "French": "Bonjour"
}

# TODO 3: Get the user's name
name = st.text_input("Your name")

# TODO 4: Create a language selection dropdown
language = st.selectbox("Language", list(greetings.keys()))

# TODO 5: Create a greeting button
if st.button("Greet me"):

    # TODO 6: Check whether the user entered a name
    if name:
        st.success(f"{greetings[language]}, {name}! 🙏")

        # TODO 7: Display flying balloons
        st.balloons()

    # TODO 8: Display warning if name is empty
    else:
        st.warning("Please type your name first.")

# TODO 9: Display thank-you message
st.write("Thank you for using Greeter! 😊")
