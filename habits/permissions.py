from rest_framework.permissions import BasePermission


class IsOwner(BasePermission):
    """Редактировать и удалять привычку может только её создатель."""

    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user
