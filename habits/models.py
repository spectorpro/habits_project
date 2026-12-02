from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


def validate_duration(value):
    """Время выполнения не больше 120 секунд."""
    if value > 120:
        raise ValidationError("Время выполнения не может превышать 120 секунд.")


def validate_periodicity(value):
    """Нельзя выполнять привычку реже, чем 1 раз в 7 дней."""
    if not 1 <= value <= 7:
        raise ValidationError("Периодичность должна быть от 1 до 7 дней.")


def validate_habit(value):
    """Комплексные правила приятных/полезных привычек."""
    if value.reward and value.related_habit:
        raise ValidationError(
            "Нельзя одновременно указывать вознаграждение и связанную привычку."
        )
    if value.related_habit and not value.related_habit.is_pleasant:
        raise ValidationError("Связанной может быть только приятная привычка.")
    if value.is_pleasant and (value.reward or value.related_habit):
        raise ValidationError(
            "У приятной привычки не может быть вознаграждения или связанной привычки."
        )


class Habit(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
        related_name="habits", verbose_name="Создатель привычки",
    )
    place = models.CharField(max_length=255, verbose_name="Место")
    time = models.TimeField(verbose_name="Время выполнения")
    action = models.CharField(max_length=255, verbose_name="Действие")
    is_pleasant = models.BooleanField(
        default=False, verbose_name="Признак приятной привычки"
    )
    related_habit = models.ForeignKey(
        "self", on_delete=models.SET_NULL, null=True, blank=True,
        related_name="linked", verbose_name="Связанная привычка",
    )
    reward = models.CharField(
        max_length=255, null=True, blank=True, verbose_name="Вознаграждение"
    )
    periodicity = models.PositiveSmallIntegerField(
        default=1, verbose_name="Периодичность в днях",
        validators=[validate_periodicity],
    )
    duration = models.PositiveSmallIntegerField(
        default=60, verbose_name="Время на выполнение, сек",
        validators=[validate_duration],
    )
    is_public = models.BooleanField(
        default=False, verbose_name="Признак публичности"
    )
    last_reminder = models.DateTimeField(
        null=True, blank=True, verbose_name="Дата последнего напоминания"
    )

    def clean(self):
        validate_habit(self)

    def save(self, *args, **kwargs):
        if not self.pk:
            self.full_clean(exclude=["owner"])
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.action} ({self.time})"

    class Meta:
        verbose_name = "Привычка"
        verbose_name_plural = "Привычки"
