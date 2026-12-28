from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Habit
from users.models import User


class HabitAPITestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="test", password="pass12345")
        self.client.force_authenticate(user=self.user)
        self.habit_data = {
            "place": "Дом", "time": "07:00", "action": "Зарядка",
            "periodicity": 1, "duration": 60,
        }

    def test_create_habit(self):
        response = self.client.post(reverse("habit-list"), self.habit_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_duration_limit(self):
        data = {**self.habit_data, "duration": 200}
        response = self.client.post(reverse("habit-list"), data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_reward_and_related_habit_conflict(self):
        pleasant = Habit.objects.create(
            owner=self.user, place="Ванна", time="07:10",
            action="Ванна с пеной", is_pleasant=True,
        )
        data = {**self.habit_data, "reward": "Чай", "related_habit": pleasant.pk}
        response = self.client.post(reverse("habit-list"), data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_only_own_habits_visible(self):
        other_user = User.objects.create_user(username="other", password="pass12345")
        Habit.objects.create(owner=other_user, **self.habit_data)
        response = self.client.get(reverse("habit-list"))
        self.assertEqual(response.data["count"], 0)

    def test_pagination_five_per_page(self):
        for i in range(7):
            Habit.objects.create(owner=self.user, **self.habit_data)
        response = self.client.get(reverse("habit-list"))
        self.assertEqual(len(response.data["results"]), 5)
        self.assertEqual(response.data["count"], 7)

    def test_cannot_edit_foreign_habit(self):
        other_user = User.objects.create_user(username="o2", password="pass12345")
        habit = Habit.objects.create(owner=other_user, **self.habit_data)
        response = self.client.patch(
            reverse("habit-detail", args=[habit.pk]), {"action": "Чужое"}
        )
        self.assertIn(
            response.status_code,
            [status.HTTP_403_FORBIDDEN, status.HTTP_404_NOT_FOUND],
        )
