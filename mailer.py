from email.message import EmailMessage
from dotenv import load_dotenv
import smtplib
import os

load_dotenv()

SENDER = os.getenv("SENDER_EMAIL")
PASSWORD = os.getenv("APP_PASSWORD")
RECEIVER = os.getenv("RECEIVER_EMAIL")

def validate_email_config():
    if not SENDER or not PASSWORD or not RECEIVER:
        raise ValueError("❌ Email configuration incomplete. Please check .env file.")
    if "@" not in SENDER or "@" not in RECEIVER:
        raise ValueError("❌ Invalid email format in .env file.")

validate_email_config()

def send_email(subject, body, attachments=[]):
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = SENDER
    msg["To"] = RECEIVER
    msg.set_content(body)

    for file in attachments:
        if not os.path.isfile(file):
            print(f"❌ Attachment not found: {file}")
            continue
        try:
            with open(file, "rb") as f:
                msg.add_attachment(
                    f.read(),
                    maintype="application",
                    subtype="octet-stream",
                    filename=os.path.basename(file)
                )
        except Exception as e:
            print(f"❌ Failed to attach file {file}: {e}")

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(SENDER, PASSWORD)
            smtp.send_message(msg)
    except smtplib.SMTPException as e:
        print(f"❌ SMTP error: {e}")
        return
    except Exception as e:
        print(f"❌ Unexpected error while sending email: {e}")
        return

    print(f"✅ Email sent to {RECEIVER}")

 