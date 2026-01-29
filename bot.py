import telebot
from config import TOKEN
from extensions import CurrencyConverter, MessageHandler, APIException

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start', 'help'])
def send_instructions(message):
    instructions = """Привет! Я бот для конвертации валют.

Как пользоваться:
<валюта1> <валюта2> <количество>

Примеры:
доллар рубль 100
евро доллар 50
рубль евро 1000

Команды:
/start, /help - справка
/values - доступные валюты"""
    bot.send_message(message.chat.id, instructions)

@bot.message_handler(commands=['values'])
def send_values(message):
    values_info = """Доступные валюты:

USD - доллар
EUR - евро
RUB - рубль"""
    bot.send_message(message.chat.id, values_info)

@bot.message_handler(content_types=['text'])
def convert_currency(message):
    try:
        base, quote, amount = MessageHandler.parse_message(message.text)
        result = CurrencyConverter.get_price(base, quote, amount)
        response = f"{amount} {base.upper()} = {result} {quote.upper()}"
        bot.send_message(message.chat.id, response)
    except APIException as e:
        bot.send_message(message.chat.id, f"Ошибка: {str(e)}")
    except Exception as e:
        bot.send_message(message.chat.id, f"Ошибка: {str(e)}")

if __name__ == '__main__':
    bot.polling(none_stop=True)