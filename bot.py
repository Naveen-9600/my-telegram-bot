import telebot
import json
import os
from flask import Flask
from threading import Thread

# Flask web server setup (Hosting server active-ah iruka udhavi seiyum)
app = Flask('')

@app.route('/')
def home():
    return "Bot is alive and running!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# Ungaloda Bot Token
BOT_TOKEN = '8927768022:AAG06dZGZVkh81dF7e7UmI9Mcko4-aDFeA4'
bot = telebot.TeleBot(BOT_TOKEN)

DB_FILE = 'database.json'

if os.path.exists(DB_FILE):
    with open(DB_FILE, 'r') as f:
        friends_photos = json.load(f)
else:
    friends_photos = {}

def save_to_db():
    with open(DB_FILE, 'w') as f:
        json.dump(friends_photos, f)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Welcome! Photo add panna /add type pannunga (Example: /add ajith).\nPhoto pakka friend name mattum type pannunga!")

@bot.message_handler(commands=['add'])
def ask_for_photo(message):
    try:
        friend_name = message.text.split(maxsplit=1)[1].lower().strip()
        msg = bot.reply_to(message, f"Ippo '{friend_name}' oda photo-vai inge send pannunga...")
        bot.register_next_step_handler(msg, save_photo, friend_name)
    except IndexError:
        bot.reply_to(message, "Thapa type pannitinga! Example format: /add vijay")

def save_photo(message, friend_name):
    if message.content_type == 'photo':
        telegram_file_id = message.photo[-1].file_id
        friends_photos[friend_name] = telegram_file_id
        save_to_db()
        bot.reply_to(message, f"Success! '{friend_name}' photo register aaiduchu.")
    else:
        bot.reply_to(message, "Ithu photo illai. Marupadium try pannunga.")

@bot.message_handler(func=lambda message: True)
def send_friend_photo(message):
    user_input = message.text.lower().strip()
    if user_input in friends_photos:
        telegram_file_id = friends_photos[user_input]
        bot.send_chat_action(message.chat.id, 'upload_photo')
        bot.send_photo(message.chat.id, telegram_file_id, caption=f"Itho unga friend {message.text} photo!")
    else:
        bot.reply_to(message, f"Sorry, '{message.text}' nu entha photo-vum illai.")

if __name__ == "__main__":
    keep_alive() # Background server start aoguthu
    print("Bot 24/7 Server ready... Running!")
    bot.polling()
