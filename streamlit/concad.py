import streamlit as st 
st.title("Concadination Operator")
first_name = st.text_input("Enter Your First Name")
last_name = st.text_input("Enter Your Last Name")

full_name = first_name + " " + last_name 

st.write("Full Name is: ",full_name)

   
