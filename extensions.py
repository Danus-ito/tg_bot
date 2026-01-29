import requests
import json

class APIException(Exception):
    pass

class CurrencyConverter:
    @staticmethod
    def get_price(base: str, quote: str, amount: str) -> float:
        try:
            amount = float(amount)
        except ValueError:
            raise APIException(f"Не удалось обработать количество '{amount}'")
        
        if amount <= 0:
            raise APIException("Количество должно быть больше 0")
        
        base = base.upper()
        quote = quote.upper()
        
        available_currencies = ['USD', 'EUR', 'RUB']
        if base not in available_currencies:
            raise APIException(f"Валюта {base} не найдена")
        if quote not in available_currencies:
            raise APIException(f"Валюта {quote} не найдена")
        
        if base == quote:
            raise APIException(f"Невозможно конвертировать {base} в {quote}")
        
        try:
            response = requests.get('https://www.cbr-xml-daily.ru/daily_json.js')
            data = json.loads(response.content)
            
            if base == 'RUB':
                if quote == 'USD':
                    rate = 1 / data['Valute']['USD']['Value']
                elif quote == 'EUR':
                    rate = 1 / data['Valute']['EUR']['Value']
                else:
                    rate = 1.0
            elif quote == 'RUB':
                if base == 'USD':
                    rate = data['Valute']['USD']['Value']
                elif base == 'EUR':
                    rate = data['Valute']['EUR']['Value']
            else:
                usd_rate = data['Valute']['USD']['Value']
                eur_rate = data['Valute']['EUR']['Value']
                
                if base == 'USD' and quote == 'EUR':
                    rate = usd_rate / eur_rate
                elif base == 'EUR' and quote == 'USD':
                    rate = eur_rate / usd_rate
            
            result = amount * rate
            return round(result, 2)
            
        except requests.RequestException:
            raise APIException("Ошибка подключения к серверу")
        except KeyError:
            raise APIException("Ошибка обработки данных")
        except Exception as e:
            raise APIException(f"Произошла ошибка: {str(e)}")

class MessageHandler:
    @staticmethod
    def parse_message(message: str) -> tuple:
        try:
            parts = message.split()
            if len(parts) != 3:
                raise APIException("Неверный формат. Используйте: <валюта1> <валюта2> <количество>")
            
            base, quote, amount = parts
            return base, quote, amount
            
        except Exception:
            raise APIException("Ошибка при разборе сообщения")