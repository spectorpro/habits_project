from datetime import timedelta

from celery import shared_task
from django.utils import timezone

from habits.models import Habit
from .services import send_message


@shared_task
def send_habit_reminders():
    """Напоминает пользователям о выполнении привычек по расписанию."""
    now = timezone.now()
    for habit in Habit.objects.exclude(owner__telegram_chat_id=None):
        last = habit.last_reminder
        if last is None:
            if habit.time <= now.time():
                _send(habit, now)
        elif now - last >= timedelta(days=habit.periodicity):
            if habit.time <= now.time():
                _send(habit, now)


def _send(habit, now):
    text = f"Время привычки! 🕒 «{habit.action}» в {habit.time} — {habit.place}"
    if habit.reward:
        text += f"\nПосле выполнения: {habit.reward}"
    elif habit.related_habit:
        text += f"\nПосле выполнения: {habit.related_habit.action}"
    response = send_message(habit.owner.telegram_chat_id, text)
    if response.ok:
        habit.last_reminder = now
        habit.save(update_fields=["last_reminder"])
