import requests
import time
import os
from bs4 import BeautifulSoup
from telegram import Bot

# ==========================
# TELEGRAM SETTINGS
# ==========================
BOT_TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = "YOUR_CHAT_ID"

# ==========================
# ETHIOPIAN AIRLINES URL
# ==========================
URL = "https://corporate.ethiopianairlines.com/AboutEthiopian/careers/results"

# Keywords related to Trainee Pilot announcements
KEYWORDS = [
    "TRAINEE PILOT",
    "ET-SPONSORED TRAINEE PILOT",
    "PILOT",
]

bot = Bot(token=BOT_TOKEN)


def send_message(text):
    bot.send_message(chat_id=CHAT_ID, text=text)


def load_last_alert():
    if os.path.exists("last_alert.txt"):
        with open("last_alert.txt", "r", encoding="utf-8") as f:
            return f.read().strip()
    return ""


def save_last_alert(text):
    with open("last_alert.txt", "w", encoding="utf-8") as f:
        f.write(text)


def check_announcements():
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(URL, headers=headers, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    page_text = soup.get_text("\n")

    matches = []

    for line in page_text.splitlines():
        line = line.strip()

        if not line:
            continue

        for keyword in KEYWORDS:
            if keyword.upper() in line.upper():
                matches.append(line)
                break

    if not matches:
        print("No Trainee Pilot announcement found.")
        return

    latest = matches[0]

    previous = load_last_alert()

    if latest != previous:

        message = (
            "✈️ NEW ETHIOPIAN AIRLINES TRAINEE PILOT UPDATE\n\n"
            f"{latest}\n\n"
            f"Check Results Page:\n{URL}"
        )

        send_message(message)

        save_last_alert(latest)

        print("Notification sent!")

    else:
        print("No new announcement.")


print("Bot started and monitoring Ethiopian Airlines results...")

import os
import time

print("Bot is running on Render...")

while True:
    try:
        check_announcements()
        time.sleep(600)  # 10 minutes
    except Exception as e:
        print("Error:", e)
        time.sleep(60)