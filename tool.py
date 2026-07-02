import smtplib
import os
from email.message import EmailMessage
from dotenv import load_dotenv
load_dotenv()

EMAIL = os.getenv("EMAIL_ADDRESS")
PASSWORD = os.getenv("EMAIL_PASSWORD")


def send_email(recipient,subject,body):
    try:
        message = EmailMessage()
        message['From'] = EMAIL
        message['To'] = recipient
        message['Subject'] = subject
        message.set_content(body)
        with smtplib.SMTP_SSL('smtp.gmail.com',465) as smtp:
            smtp.login(EMAIL,PASSWORD)
            smtp.send_message(message)
        return "Email Sent successfully!"
    except Exception as e:
        return f"Failed to send email: {e}"



