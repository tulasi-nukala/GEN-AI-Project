import streamlit as st

st.markdown("<h1 style='text-align:center;color:blue;'>Smart Attendance Insight Generator</h1>", unsafe_allow_html=True)

st.markdown("<h3 style='color:green;'>Select Roll Number</h3>", unsafe_allow_html=True)
roll = st.selectbox("", ["101","102","103","104","105"])

st.markdown("<h3 style='color:orange;'>Total Classes</h3>", unsafe_allow_html=True)
total = st.number_input("", min_value=1)

st.markdown("<h3 style='color:purple;'>Classes Attended</h3>", unsafe_allow_html=True)
attended = st.number_input(" ", min_value=0)

if st.button("Check Attendance"):

    percentage = (attended / total) * 100

    st.session_state.roll = roll
    st.session_state.percentage = percentage

    st.switch_page("pages/result.py")