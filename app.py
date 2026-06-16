import streamlit as st
st.title("registration form")
name=st.text_input("enter the name")
email=st.text_input("enter the email")
age=st.number_input("age",min_value=1,max_value=100)
gender=st.radio("select Gender",["male","female","other"])
course=st.selectbox("select course",["python","java","c++"])
if st.button("registration"):
    if name and email:
        st.success("registration successful")
    else:
        st.error("please fill all the details")