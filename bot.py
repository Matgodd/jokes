import telebot
import random
API_TOKEN = '8286276912:AAEoAxXNBq3fKd_Vmu4K5MUTuyDnHSdBaHs'

bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['joke'])
def joke_handler(message):
    jokes = [
        "Почему программисты путают Хэллоуин и Рождество? Потому что Oct 31 == Dec 25.",
        "Программист ставит два стакана на тумбочку: полный (на случай, если захочет пить) и пустой (на случай, если не захочет).",
        "— Папа, а почему солнце встает на востоке? — Сынок, работает — не трогай!",
        "В мире есть 10 типов людей: те, кто понимает двоичную систему, и те, кто нет."
    ]
    random_joke = random.choice(jokes)
    bot.reply_to(message, random_joke)

bot.polling()
