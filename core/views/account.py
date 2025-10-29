# core/views/account.py

from rest_framework import generics, permissions
from core.models import Account
from core.serializers import AccountSerializer
from core.permissions import IsStaffUser

class ManageAccountView(generics.ListAPIView):
    """
    Manage the authenticated user's account.
    This is a protected endpoint.
    """
    serializer_class = AccountSerializer
    
    # 1. This is the security lock:
    # Only users who provide a valid token can access this view.
    permission_classes = [permissions.IsAuthenticated]

    # 2. This is the privacy filter:
    # We override get_queryset to ensure a user
    # can ONLY see their own account details.
    def get_queryset(self):
        """Retrieve and return the account for the authenticated user"""
        # self.request.user is the user object that Django
        # finds based on the provided token.
        return Account.objects.filter(user=self.request.user)
    

class AccountListView(generics.ListAPIView):
    """
    Endpoint for staff to view all accounts.
    This is a protected endpoint, accessible only by staff.
    """
    serializer_class = AccountSerializer
    permission_classes = [permissions.IsAuthenticated, IsStaffUser]
    queryset = Account.objects.all().order_by('user__email')


class AccountCreateView(generics.CreateAPIView):
    """
    Endpoint for staff to manually create a bank account for an existing user.
    """
    serializer_class = AccountSerializer
    # Only staff can access this endpoint
    permission_classes = [permissions.IsAuthenticated, IsStaffUser]