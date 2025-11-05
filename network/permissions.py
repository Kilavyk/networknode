from rest_framework.permissions import BasePermission


class IsActiveUser(BasePermission):
    """Разрешение для аутентифицированных и активных пользователей."""

    def has_permission(self, request, view):
        """Проверяет, аутентифицирован ли пользователь и является ли он активным."""
        return request.user.is_authenticated and request.user.is_active
