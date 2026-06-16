import streamlit as st
st.title("METRO+CAB BOOKING")
#Metro station list
station=[
    "Select",
    "JNTU",
    "NAGOLE",
    "UPPAL",
    "LB NAGAR",
]
from_station=st.selectbox("from station",station)
to_station=st.selectbox("to station",station)
tickets=st.number_input("number of tickets",min_value=1,value=1)
need_cab=st.radio("DO YOU NEED A CAB?",
                    ["YES", "NO"],
                    index=None)
cab_destination=""
cab_fare=0
if need_cab=="YES":
    cab_destination=st.text_input("Destination")
    cab_fare=130
if st.button("BOOK"):
    if from_station==to_station:
        st.error("Both stations are same!")
    else:
        metro_fare=30*tickets
        total=metro_fare+cab_fare
        st.success(f"Booking successful!")
        st.subheader("**Bill Details**")
        st.write(f"From Station: {from_station}")
        st.write(f"To Station: {to_station}")
        st.write(f"Tickets: {tickets}")
        st.write(f"Metro: {metro_fare}")
        if need_cab=="YES":
            st.write(f"cab from: {from_station}")
            st.write(f"cab to: {cab_destination}")
            st.write(f"cab fare: {cab_fare}")
            st.write(f"Total Fare: {total}")