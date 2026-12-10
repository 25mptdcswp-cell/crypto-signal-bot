import os
import requests, time, threading
from flask import Flask

BOT_TOKEN = os.environ.get("9138852258:AAHbTrFfOjrSij-1hu4MhGkGhYaaq998BiQ")
CHAT_ID = os.environ.get("8607334049")

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is Running!"

COINS = ["BTCUSDT","ETHUSDT","SOLUSDT","BNBUSDT","XRPUSDT","DOGEUSDT","ADAUSDT","AVAXUSDT","LINKUSDT","TONUSDT"]

def get_price(symbol):
    try:
        url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}"
        return float(requests.get(url).json()['price'])
    except:
        return 0

def send_msg(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage?chat_id={CHAT_ID}&text={text}"
    requests.get(url)

def check_signals():
    while True:
        for coin in COINS:
            price = get_price(coin)
            if price == 0:
                continue
            entry = price
            sl = entry * 0.99
            tp1 = entry * 1.02
            tp2 = entry * 1.04
            msg = f"Signal {coin} LONG Entry {entry} TP1 {tp1} TP2 {tp2} SL {sl} Leverage 10x"
            print(msg)
            time.sleep(2)
        time.sleep(900)

threading.Thread(target=check_signals, daemon=True).start()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
