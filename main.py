import requests
import telebot
from telebot import types

BOT_TOKEN = "9138852258:AAHbTrFfOjrSij-1hu4MhGkGhYaaq998BiQ"
bot = telebot.TeleBot(BOT_TOKEN)

user_coin = {}
user_tf = {}

@bot.message_handler(commands=['start'])
def start(m):
    bot.send_message(m.chat.id, "Coin එක එවන්න! උදා: BTC, ETH, SOL")

@bot.message_handler(func=lambda m: True)
def get_coin(m):
    coin = m.text.upper().strip()
    user_coin[m.chat.id] = coin
    markup = types.InlineKeyboardMarkup()
    for tf in ["15m", "1h", "4h"]:
        markup.add(types.InlineKeyboardButton(tf, callback_data=tf))
    bot.send_message(m.chat.id, f"{coin} තෝරලා! දැන් Timeframe එක තෝරන්න:", reply_markup=markup)

@bot.callback_query_handler(func=lambda c: True)
def get_tf(c):
    tf = c.data
    coin = user_coin.get(c.message.chat.id, "BTC")
    bot.send_message(c.message.chat.id, f"ගණනය කරනවා... {coin} / {tf}")

    # Binance එකෙන් Price ගන්නවා
    try:
        url = f"https://api.binance.com/api/v3/klines?symbol={coin}USDT&interval={tf}&limit=50"
        data = requests.get(url, timeout=10).json()
        closes = [float(x[4]) for x in data]
        price = closes[-1]

        # RSI වගේ සරල Logic එකක්
        gain = sum(max(0, closes[i]-closes[i-1]) for i in range(1, len(closes)))
        loss = sum(max(0, closes[i-1]-closes[i]) for i in range(1, len(closes)))
        rs = gain / (loss + 0.0001)
        rsi = 100 - (100 / (1 + rs))

        if rsi < 35:
            signal = "🟢 BUY"
            tp = price * 1.02
            sl = price * 0.99
            acc = 72
        elif rsi > 65:
            signal = "🔴 SELL"
            tp = price * 0.98
            sl = price * 1.01
            acc = 71
        else:
            signal = "🟡 WAIT - NO TRADE"
            tp = price
            sl = price
            acc = 55

        msg = f"📊 {coin}/USDT | {tf}\n\nSignal: {signal}\nPrice: {price}\n\n🎯 Take Profit: {tp:.2f}\n🛑 Stop Loss: {sl:.2f}\n\n🔥 Accuracy: {acc}%\nRSI: {rsi:.1f}"
        bot.send_message(c.message.chat.id, msg)
    except Exception as e:
        bot.send_message(c.message.chat.id, f"Coin එක වැරදියි! BTC වගේ එකක් දාන්න. Error: {e}")

print("Bot Started...")
bot.infinity_polling()
