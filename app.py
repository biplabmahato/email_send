import streamlit as st
import os
from dotenv import load_dotenv
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail

# Load environment variables
load_dotenv()

SENDGRID_API_KEY = os.getenv("SENDGRID_API_KEY")
TO_EMAIL = "cybersentra.contact@gmail.com"  # Updated professional email

st.set_page_config(page_title="Contact Us", page_icon="📩", layout="centered")

st.markdown(
    """
    <h1 style='text-align:center; color:#0ea5e9;'>📩 Contact Us</h1>
    <p style='text-align:center; color:gray;'>We’d love to hear from you! Fill out the form below.</p>
    """, 
    unsafe_allow_html=True,
)

with st.form("contact_form"):
    name = st.text_input("Your Name")
    email = st.text_input("Your Email")
    message = st.text_area("Your Message")
    submit = st.form_submit_button("Send Message")

    if submit:
        if name and email and message:
            try:
                sg = SendGridAPIClient(SENDGRID_API_KEY)
                mail = Mail(
                    from_email=email,
                    to_emails=TO_EMAIL,
                    subject=f"New message from {name}",
                    html_content=f"""<strong>Sender:</strong> {name}<br>
                    <strong>Email:</strong> {email}<br><br>
                    <strong>Message:</strong><br>{message}"""
                )
                sg.send(mail)
                st.success("✅ Your message has been sent successfully!")
            except Exception as e:
                st.error(f"❌ Error sending message: {e}")
        else:
            st.warning("⚠️ Please fill out all fields before submitting.")
