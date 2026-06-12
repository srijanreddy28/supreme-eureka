import streamlit as st

st.title("Welcome to My Streamlit")

name = st.text_input("Enter your name")

if name:st.write(f"Hello {name}")

age = st.slider("Select your age", 1,100)
st.write("Age:", age)

if st.button("Celebrate"):st.balloons()
    