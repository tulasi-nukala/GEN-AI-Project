import streamlit as st
import smtplib

st.markdown("<h1 style='text-align:center;color:red;'>Attendance Result</h1>", unsafe_allow_html=True)

# Back button
if st.button("⬅ Back"):
    st.switch_page("app.py")

roll = st.session_state.get("roll","")
percentage = st.session_state.get("percentage",0)

st.write("Roll Number:", roll)
st.write("Attendance Percentage:", round(percentage,2), "%")

# student emails
student_emails = {
"101": "sumasree929@gmail.com",
"102": "sravanipedda1919@gmail.com",
"103": "jhansimotepalli@gmail.com",
"104": "navyasri9730@gmail.com",
"105": "sumasreerunjala111@gmail.com"
}

# attendance result
if percentage >= 75:

    st.success("Good Attendance 👍")

else:

    st.error("Warning: Attendance below 75%. Must attend classes regularly.")

    sender = "mahimaglory9951@gmail.com"
    password = "nhzlgunfqljzdure"
    receiver = student_emails.get(roll)

    message = f"""Subject: Attendance Warning

Dear Student,

Your attendance is {round(percentage,2)}%.
It is below 75%.

Please attend classes regularly.

Regards
Smart Attendance System
"""

    try:

        server = smtplib.SMTP("smtp.gmail.com",587)
        server.starttls()
        server.login(sender,password)
        server.sendmail(sender,receiver,message)
        server.quit()

        st.info("Warning email sent successfully 📧")

    except Exception as e:

        st.write("Email sending failed:", e)