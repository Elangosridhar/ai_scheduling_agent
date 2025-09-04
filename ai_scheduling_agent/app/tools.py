# app/tools.py
import os, csv, smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication

SENDER_EMAIL = "your_email@gmail.com"
SENDER_PASSWORD = ""  # leave blank to simulate

def send_confirmation_email(to_email, patient_name, appointment, form_path="app/forms/New Patient Intake Form.pdf"):
    subject = "Appointment Confirmation"
    body = f"""
    Dear {patient_name},

    Your appointment has been scheduled.

    Doctor: {appointment['doctor']}
    Date: {appointment['date']}
    Time: {appointment['start']} - {appointment['end']}
    Location: {appointment['location']}

    Please fill out the attached New Patient Intake Form before your visit.

    Thank you,
    AI Scheduling Agent
    """

    if not SENDER_PASSWORD:
        os.makedirs("app/outbox", exist_ok=True)
        with open("app/outbox/outbox_emails.csv", "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow([to_email, patient_name, subject, body])
        return

    msg = MIMEMultipart()
    msg["From"] = SENDER_EMAIL
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    if os.path.exists(form_path):
        with open(form_path, "rb") as f:
            part = MIMEApplication(f.read(), Name=os.path.basename(form_path))
        part["Content-Disposition"] = f'attachment; filename="{os.path.basename(form_path)}"'
        msg.attach(part)

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(SENDER_EMAIL, SENDER_PASSWORD)
    server.send_message(msg)
    server.quit()

def send_sms(to_phone, message):
    os.makedirs("app/outbox", exist_ok=True)
    with open("app/outbox/outbox_sms.csv", "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([to_phone, message])
