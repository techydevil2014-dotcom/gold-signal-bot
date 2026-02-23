import requests
import time
from datetime import datetime

# === CONFIGURATION ===
BOT_TOKEN = "8387678405:AAGq0yIWXeNCUmdx4Qj5fzm7WHtci3kA1lk"
CHAT_ID = "8573459395"
SYMBOL = "XAUUSD"

# === Helper: Send message to Telegram ===
def send_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": message}
    try:
        requests.post(url, data=data)
    except:
        pass

# === Fake price fetch (for testing) ===
# Later we'll replace with real data from Investing.com or API
def get_current_price():
    # Simulate price movement (replace with real fetch later)
    import random
    return round(5150 + random.uniform(-5, 5), 2)

# === Main loop ===
send_telegram("✅ Bot started! Watching gold for signals...")

while True:
    try:
        price = get_current_price()
        now = datetime.now().strftime("%H:%M")
        print(f"{now} - Price: {price}")

        # Simple test logic (replace with your 4H/1H/15M/5M rules later)
        if price > 5155:
            send_telegram(f"🚨 BUY SIGNAL\nEntry: {price}\nSL: {price-5}\nTP: {price+10}")
        elif price < 5145:
            send_telegram(f"🚨 SELL SIGNAL\nEntry: {price}\nSL: {price+5}\nTP: {price-10}")

        time.sleep(60)  # Check every 60 seconds

    except Exception as e:
        send_telegram(f"⚠️ Error: {str(e)}")
        time.sleep(60)
