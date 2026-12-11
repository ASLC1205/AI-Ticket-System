from rest_framework.permissions import BasePermission


class IsAdmin(BasePermission):

    message = "Only administrators can access this resource."

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == 'ADMIN'
            and request.user.is_staff
        )


class IsAgent(BasePermission):

    message = "Only agents can access this resource."

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == 'AGENT'
        )