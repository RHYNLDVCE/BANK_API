# core/permissions.py

from rest_framework import permissions

class IsStaffUser(permissions.BasePermission):
    """
    Custom permission to only allow users with user_type='STAFF'.
    """
    message = "You do not have permission to perform this action."

    def has_permission(self, request, view):
        # Check if the user is authenticated
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Check if the authenticated user is a 'STAFF' user
        return request.user.user_type == 'STAFF'

# --- ADD THIS NEW CLASS ---

class IsRegularUser(permissions.BasePermission):
    """
    Custom permission to only allow users with user_type='REGULAR'.
    """
    message = "Only regular users can perform this action."

    def has_permission(self, request, view):
        # Check if the user is authenticated
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Check if the authenticated user is a 'REGULAR' user
        return request.user.user_type == 'REGULAR'