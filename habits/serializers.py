from django.core.exceptions import ValidationError
from rest_framework import serializers

from .models import Habit, validate_habit


class HabitSerializer(serializers.ModelSerializer):
    owner = serializers.HiddenField(default=serializers.CurrentUserDefault())

    class Meta:
        model = Habit
        fields = "__all__"
        read_only_fields = ("owner",)

    def validate(self, data):
        instance = Habit(**data)
        try:
            instance.clean()
        except ValidationError as e:
            raise serializers.ValidationError(e.messages)
        return data


class PublicHabitSerializer(HabitSerializer):
    class Meta(HabitSerializer.Meta):
        fields = ("id", "owner", "place", "time", "action", "duration")
