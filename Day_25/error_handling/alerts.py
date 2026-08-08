import os
import smtplib

from email.message import EmailMessage


def send_alert(
    subject,
    message
):

    sender = os.getenv(
        "ALERT_EMAIL"
    )

    password = os.getenv(
        "ALERT_PASSWORD"
    )

    receiver = os.getenv(
        "ALERT_RECEIVER"
    )

    if not all([
        sender,
        password,
        receiver
    ]):

        print(
            "Email configuration "
            "not available."
        )

        return

    email = EmailMessage()

    email["Subject"] = subject
    email["From"] = sender
    email["To"] = receiver

    email.set_content(message)

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465
    ) as smtp:

        smtp.login(
            sender,
            password
        )

        smtp.send_message(
            email
        )