from rest_framework.routers import DefaultRouter

from .views import HabitViewSet, PublicHabitListAPIView

router = DefaultRouter()
router.register("habits", HabitViewSet)

urlpatterns = router.urls + [
    path("habits/public/", PublicHabitListAPIView.as_view(), name="public-habits"),
]
