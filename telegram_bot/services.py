import os
import requests

API_URL = f"https://api.telegram.org/bot{os.getenv('BOT_TOKEN')}/sendMessage"


def send_message(chat_id, text):
    """Отправка сообщения пользователю через API Telegram."""
    return requests.post(API_URL, json={"chat_id": chat_id, "text": text}, timeout=10)
