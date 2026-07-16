import os
import smtplib
from email.mime.text import MIMEText
from datetime import datetime

# 1. Calculate which note to send based on days passed since start date
START_DATE = datetime(2026, 7, 16)  # Year, Month, Day you want to start
days_passed = (datetime.now() - START_DATE).days

with open("notes.txt", "r") as file:
    notes = [line.strip() for line in file.readlines() if line.strip()]

# Loop back to the beginning if you run out of notes
current_note = notes[days_passed % len(notes)]

# 2. Email setup using GitHub Secrets (we will set these up later)
SENDER_EMAIL = os.environ["SENDER_EMAIL"]
SENDER_PASSWORD = os.environ["SENDER_PASSWORD"]
RECEIVER_EMAIL = os.environ["RECEIVER_EMAIL"]

msg = MIMEText(current_note)
msg["Subject"] = "❤️ Your Daily Note"
msg["From"] = SENDER_EMAIL
msg["To"] = RECEIVER_EMAIL

# 3. Connect to Gmail's server and send
try:
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, msg.as_string())
    print("Daily note sent successfully!")
except Exception as e:
    print(f"Error sending email: {e}")
