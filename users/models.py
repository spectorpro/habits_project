from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Пользователь с полем ID чата Telegram."""
    telegram_chat_id = models.CharField(
        max_length=100, blank=True, null=True, verbose_name="ID чата Telegram"
    )
