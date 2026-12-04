"""👨‍💻 About Developer & Contact — profile and quick-connect form."""

import logging
import re
import smtplib
from email.message import EmailMessage

import streamlit as st

from optionlab.config import ASSETS_DIR, GITHUB, LINKEDIN


st.title("👨‍💻 About & Contact")

profile_col, contact_col = st.columns([1, 1], gap="large")

with profile_col:
    st.subheader("About the Developer")
    developer_photo = ASSETS_DIR / "ajeet_img.png"
    if developer_photo.is_file():
        photo_col, _ = st.columns([1, 3])
        with photo_col:
            st.image(developer_photo, width=120, caption="Ajeet Kumar")
        st.markdown(
            """<style>
            [alt="Ajeet Kumar"]{
                width:120px !important;
                height:120px !important;
                object-fit:cover;
                border-radius:50% !important;
                border:3px solid var(--accent);
                box-shadow:0 4px 14px rgba(0,0,0,.28);
            }
            </style>""",
            unsafe_allow_html=True,
        )
    else:
        st.info("Developer photo is not available in this deployment.")

    st.markdown(
        '''<div class="info-card" style="text-align:center">
        <h3>Ajeet Kumar</h3>
        <div class="section-note">Quantitative Finance Professional<br>Bangalore, India</div>
        </div>''',
        unsafe_allow_html=True,
    )

    st.markdown(
        "Hi, I'm **Ajeet Kumar** — a quantitative finance professional based in Bangalore. I hold a "
        "**B.Tech in IT** (AKTU), an **M.Tech in CSE** (NSUT Delhi, CGPA 7.92), and an **M.Sc. in "
        "Financial Engineering** from **WorldQuant University** (88%).\n\n"
        "I work at the intersection of technology and finance, applying quantitative methods and "
        "machine learning to real-world problems. Projects span portfolio optimization, "
        "Fama-French factor analysis and covariance denoising, with experience in quantitative "
        "research and computer vision.\n\n"
        "I am seeking a full-time role in **quantitative research or financial engineering**."
    )

    b1, b2, b3 = st.columns(3)
    b1.link_button("📧 Email", "mailto:ajeetk095@gmail.com", width="stretch")
    b2.link_button("💼 LinkedIn", LINKEDIN, width="stretch")
    b3.link_button("🐙 GitHub", GITHUB, width="stretch")

with contact_col:
    st.subheader("Contact")
    st.caption("Send a message about opportunities, research collaborations or feedback.")

    with st.form("contact_form"):
        name = st.text_input("Name")
        email = st.text_input("Email")
        subject = st.text_input("Subject")
        message = st.text_area("Message", height=180)
        submitted = st.form_submit_button("Send Message", width="stretch")

    if submitted:
        errors = []
        if len(name.strip()) < 2:
            errors.append("Please enter your name (min. 2 characters).")
        if "\r" in name or "\n" in name:
            errors.append("Name cannot contain line breaks.")
        if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email or ""):
            errors.append("Please enter a valid email address.")
        if len(subject.strip()) < 3:
            errors.append("Subject must be at least 3 characters.")
        if "\r" in subject or "\n" in subject:
            errors.append("Subject cannot contain line breaks.")
        if len(message.strip()) < 10:
            errors.append("Message must be at least 10 characters.")

        if errors:
            for error in errors:
                st.error(error)
        else:
            try:
                email_settings = st.secrets.get("email", {})
                smtp_host = email_settings.get("smtp_host", "smtp.gmail.com")
                smtp_port = int(email_settings.get("smtp_port", 465))
                smtp_username = email_settings.get("username", "")
                smtp_password = email_settings.get("password", "")
                to_address = email_settings.get("to_address", "ajeetk095@gmail.com")

                if not smtp_username or not smtp_password:
                    raise RuntimeError("Contact email credentials are not configured.")

                mail = EmailMessage()
                mail["From"] = smtp_username
                mail["To"] = to_address
                mail["Reply-To"] = email.strip()
                mail["Subject"] = subject.strip()
                mail.set_content(
                    f"New contact form message\n\n"
                    f"Name: {name.strip()}\n"
                    f"Email: {email.strip()}\n"
                    f"Subject: {subject.strip()}\n\n"
                    f"Message:\n{message.strip()}"
                )

                with smtplib.SMTP_SSL(smtp_host, smtp_port, timeout=20) as smtp:
                    smtp.login(smtp_username, smtp_password)
                    smtp.send_message(mail)

                st.success("✅ Your message was sent successfully. Thank you!")
            except Exception:
                logging.exception("Failed to send contact form email")
                st.error(
                    "We couldn't send your message right now. Please try again later or email "
                    "ajeetk095@gmail.com directly."
                )

    st.markdown(
        """<div class="section-note">Typical response time: within 24–48 hours. Please include the
        role or collaboration context in your message.</div>""",
        unsafe_allow_html=True,
    )
