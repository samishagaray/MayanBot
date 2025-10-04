import telebot
import time
from datetime import datetime, timedelta

TOKEN = "YOUR_BOT_TOKEN_HERE"  # ← هنا تحط التوكن حقك بين علامتي التنصيص
bot = telebot.TeleBot(TOKEN)

reminders = {}

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "هلا! أنا ميان 🌸 ذكّرني بأي شي تبغاه وراح أقولك وقت الموعد 🕒\nاكتب مثلاً: ذكّرني أروح الجيم بعد 10 دقايق")

@bot.message_handler(func=lambda message: True)
def reminder_handler(message):
    text = message.text.lower()
    if "ذكّرني" in text:
        try:
            parts = text.split("بعد")
            task = parts[0].replace("ذكّرني", "").strip()
            time_part = parts[1].strip()
            minutes = int(time_part.split()[0])
            remind_time = datetime.now() + timedelta(minutes=minutes)
            reminders[message.chat.id] = (task, remind_time)
            bot.reply_to(message, f"تمام حبيبي ❤️ بذكّرك {task} بعد {minutes} دقيقة ⏰")
        except:
            bot.reply_to(message, "ما فهمت الوقت بالضبط، حاول تقول مثلاً: ذكّرني أشرب موية بعد ٥ دقايق")
    else:
        bot.reply_to(message, "قول لي 'ذكّرني بـ...' ومع الوقت يا الغالي ❤️")

def check_reminders():
    while True:
        now = datetime.now()
        for chat_id, (task, remind_time) in list(reminders.items()):
            if now >= remind_time:
                bot.send_message(chat_id, f"ها يا سامي 😄 الوقت حان: {task} ⏰")
                del reminders[chat_id]
        time.sleep(5)

import threading
threading.Thread(target=check_reminders, daemon=True).start()

bot.polling()
