import streamlit as st
from datetime import date

st.title("Age Calculator App")

name = st.text_input("Enter your Name")
dob = st.date_input("Enter your Date of Birth")


if st.button("Calculate Age"):
    
    today = date.today()
    
   
    age = today.year - dob.year
    
    
    if (today.month, today.day) < (dob.month, dob.day):
        age -= 1
    
    if name:
        st.success(f"Hello {name}, your age is {age} years.")
    else:
        st.warning("Please enter your name.")