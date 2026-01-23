import random
import smtplib
from email.mime.text import MIMEText
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Generate numbers
main = sorted(random.sample(range(1, 51), 5))
bonus = sorted(random.sample(range(1, 13), 2))
message_body = f"Your lottery numbers:\nMain: {main}\nBonus: {bonus}"

# Email config
sender = "sztuczka24@wp.pl"
receiver = "sztuczka24@wp.pl"
password = os.getenv("EMAIL_PASSWORD")  # Fetch password from .env file

if not password:
    raise ValueError("Email password not found. Make sure it's set in the .env file.")

# Create and send email
try:
    msg = MIMEText(message_body)
    msg['Subject'] = 'Your Lottery Numbers'
    msg['From'] = sender
    msg['To'] = receiver

    print("Sending this message:\n", message_body)

    # Send via SMTP
    with smtplib.SMTP_SSL("smtp.wp.pl", 465) as server:
        server.login(sender, password)
        server.send_message(msg)
        print("Email sent successfully.")

except Exception as e:
    print("Failed to send email:", str(e))