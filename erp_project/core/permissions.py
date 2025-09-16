# core/permissions.py

from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminUser(BasePermission):
    """
    Allows access only to admin users.
    """
    def has_permission(self, request, view):
        # This new code safely checks if the user has an employee profile
        # before trying to access the role.
        if not request.user or not request.user.is_authenticated:
            return False

        # Use hasattr() to prevent the "RelatedObjectDoesNotExist" error.
        return hasattr(request.user, 'employee') and request.user.employee.role == 'ADMIN'

class IsManagerUser(BasePermission):
    """
    Allows access only to manager users.
    """
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.employee.role == 'MANAGER')

class IsEmployeeUser(BasePermission):
    """
    Allows access only to regular employee users.
    """
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.employee.role == 'EMPLOYEE')

from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdminOrManager(BasePermission):
    """
    Allows access to Admins or Managers.
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        # Use hasattr() to safely check for the employee profile
        # before checking the role.
        return (
            hasattr(request.user, 'employee') and
            request.user.employee.role in ['ADMIN', 'MANAGER']
        )

class IsOwnerOrReadOnly(BasePermission):
    """
    Object-level permission to only allow owners of an object to edit it.
    Assumes the model instance has a `user` attribute.
    """
    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed to any request,
        # so we'll always allow GET, HEAD or OPTIONS requests.
        if request.method in SAFE_METHODS:
            return True

        # Instance must have an attribute named `user`.
        return obj.user == request.user