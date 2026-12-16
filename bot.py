
import os
import requests

TOKEN = os.getenv("RUBIKA_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")

def send_message(text):
    url = f"https://messengerg2b1.iranlms.ir/v3/{TOKEN}/sendMessage"

    response = requests.post(
        url,
        json={
            "chat_id": CHANNEL_ID,
            "text": text
        },
        timeout=20
    )

    response.raise_for_status()
    result = response.json()

    if result.get("status") != "OK":
        raise RuntimeError("ارسال پیام ناموفق بود")

    return result

if __name__ == "__main__":
    if not TOKEN or not CHANNEL_ID:
        raise ValueError("تنظیمات ربات کامل نیست")

    send_message("🔥 ربات COD NEWS آماده آزمایش است!")

