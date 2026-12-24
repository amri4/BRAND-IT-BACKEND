import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

def send_verification_email(recipient, first_name, last_name, code):

    full_name = f"{first_name} {last_name}"

    message = EmailMessage()
    sender = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_PASSWORD")
    print("Email loaded:", bool(sender))
    print("Password loaded:", bool(password))

    message["From"] = sender
    message["To"] = recipient
    message["Subject"] = "Everyday Account Verification"

    message.set_content(
        f"""
        Hello, {full_name}!

        Welcome to Everyday! A small app developed by Amri.

        Here is your OTP Code:
                {code}

        Note: The code lasts 10 minutes.
        """
    )
    server = None
    try:
        server = smtplib.SMTP_SSL(host="smtp.gmail.com", port=465)
        print("Connected")
        server.login(sender, password)
        print("Logged in")
        server.send_message(message)
        print("Email sent")
        return True
    except Exception as error:
        import traceback
        traceback.print_exc()
        return False

    finally:
        if server is not None:
            server.close()