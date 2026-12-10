import os
import requests
import threading
import time
from flask import Flask

app = Flask(__name__)

# මෙතන ඔයාගේ ඒවා දාන්න
BOT_TOKEN = "9138852258:AAHbTrFfOjrSij-1hu4MhGkGhYaaq998BiQ"
CHAT_ID = "8607334049"

def send_msg(msg):
    try:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        requests.post(url, data={"chat_id": CHAT_ID, "text": msg}, timeout=10)
        print("Sent to Telegram!")
    except Exception as e:
        print("Send Error:", e)

def check_signals():
    while True:
        # TEST එකට හැම වෙලාවෙම Signal එකක් යවනවා
        msg = "🚀 TEST SIGNAL: Bot is Working! Price: 100.0"
        print(msg)
        send_msg(msg)
        time.sleep(60)

@app.route('/')
def home():
    return "Bot is Running!"

if __name__ == "__main__":
    # Signal Thread එක Start කරනවා
    t = threading.Thread(target=check_signals, daemon=True)
    t.start()
    app.run(host="0.0.0.0", port=10000)
