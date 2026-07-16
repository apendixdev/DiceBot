import random
import telebot
import json
import os
import datetime
from config import token

# переменные
bot = telebot.TeleBot(token)
part = os.getcwd()
USERS_FILE = open(part + "\\users\\users.json")
data = json.load(USERS_FILE)
USERS_FILE.close()

# funcs

def get_register(message):
    text = message.text
    user_id = message.from_user.id
    user_name = message.from_user.username

    # чтение
    with open(part + "\\users\\users.json", "r", encoding="utf8") as user_file:
        users = json.load(user_file)

    # запись пользователя
    users[str(user_id)] = {
        "name": text,
        "id": user_id,
        "balance": 0
    }

    # сохранение файла
    with open(part + "\\users\\users.json", "w", encoding="utf8") as user_file:
        json.dump(users, user_file, ensure_ascii=False, indent=4)

    global data
    data = users

    bot.send_message(message.chat.id, "Вы зарегестрировались! Введите /menu")




@bot.message_handler(commands=['start'])
def RegisterOrLogin(message):
    # переменные

    user_id = message.from_user.id
    registered = "Вы уже зарегестрированы. Введите /menu"
    register = "Для регистрации, введите ваш ник: "


    # if and else
    if str(user_id) in data:
        bot.send_message(message.chat.id, registered)
    else:
        msg_register = bot.send_message(message.chat.id, register)
        bot.register_next_step_handler(msg_register, get_register)

@bot.message_handler(commands=['menu'])
def Menu(message):
    user_id = str(message.from_user.id)
    USERS_PATH = part + "\\users\\users.json"
    with open(USERS_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    if user_id in data:
        user_data = data[str(user_id)]
        info = (f"Информация о вашем аккаунте:\n"
                f"Имя: {user_data['name']}\n"
                f"Баланс: {user_data['balance']}\n"
                f"Для того, чтобы бросить кубик, введите /dice.")

        bot.send_message(message.chat.id, info)
    else:
        bot.send_message(message.chat.id,"Вы не зарегестрированы. Введите /start.")

@bot.message_handler(commands=['dice'])
def Dice(message):
    counts = random.randint(100, 600)
    user_id = str(message.from_user.id)
    user_data = data[str(user_id)]
    trueOrFalse = ["True", "False"]
    dice = random.choice(trueOrFalse)
    diceError = "Вы не смогли получить рублей."
    if user_id in data:
        if dice == "True":
            dice2 = (f"Вы получили: {counts} рублей.")
            log_dice_enter = (f"Пользователь {user_id} прописал /dice. Выйграл рублей: {counts}" + "\n")
            bot.send_message(message.chat.id, dice2)
            data[str(user_id)]["balance"] += counts
            with open(part + "\\users\\users.json", "w") as user_file:
                json.dump(data, user_file, ensure_ascii=False, indent=4)

            with open(part + "\\logs\\logs.json", "a", encoding="utf8") as log:
                log.write(log_dice_enter)
        elif dice == "False":
            bot.send_message(message.chat.id, "Вы не смогли получить рубли.")
        else:
            bot.send_message(message.chat.id, "Вы не зарегестрированы: Введите /start.")

bot.infinity_polling()