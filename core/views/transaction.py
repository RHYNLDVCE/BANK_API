from rest_framework import generics, permissions, status
from rest_framework.response import Response
from django.db.models import F
from django.shortcuts import get_object_or_404
from django.db import transaction

from core.models import Account
from core.serializers import (
    DepositSerializer, 
    WithdrawSerializer, 
    TransferSerializer
)
from core.permissions import IsStaffUser, IsRegularUser

class DepositView(generics.GenericAPIView):
    """
    Endpoint for staff to deposit money into an account.
    This is a protected endpoint, accessible only by staff.
    """
    serializer_class = DepositSerializer
    permission_classes = [permissions.IsAuthenticated, IsStaffUser]

    @transaction.atomic
    def post(self, request, *args, **kwargs):
        print("--- DEPOSIT REQUEST DATA START ---")
        print(request.data)
        print(type(request.data))
        print("--- DEPOSIT REQUEST DATA END ---")

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        data = serializer.validated_data
        account_number = data['account_number']
        amount = data['amount']

        # Retrieve account safely
        try:
            account = Account.objects.select_for_update().get(account_number=account_number)
        except Account.DoesNotExist:
            return Response(
                {"detail": "Account not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        # Use F() expressions for safe concurrent updates
        account.balance = F('balance') + amount
        account.save()
        account.refresh_from_db()

        return Response(
            {
                "detail": "Deposit successful.",
                "account_number": account.account_number,
                "new_balance": account.balance
            },
            status=status.HTTP_200_OK
        )


class WithdrawView(generics.GenericAPIView):
    """
    Endpoint for regular users to withdraw money from their own account.
    This is a protected endpoint, accessible only by regular users.
    """
    serializer_class = WithdrawSerializer
    permission_classes = [permissions.IsAuthenticated, IsRegularUser]

    def get_serializer_context(self):
        """
        Pass the request context to the serializer.
        This is so the serializer can access the user's account
        to check for sufficient funds.
        """
        return {'request': self.request}

    @transaction.atomic
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        amount = serializer.validated_data['amount']
        
        account = Account.objects.select_for_update().get(user=request.user)

        account.balance = F('balance') - amount
        account.save()
        
        account.refresh_from_db()

        return Response(
            {
                "detail": "Withdrawal successful.",
                "account_number": account.account_number,
                "new_balance": account.balance
            },
            status=status.HTTP_200_OK
        )


class TransferView(generics.GenericAPIView):
    """
    Endpoint for regular users to transfer money to another account.
    This is a protected endpoint, accessible only by regular users.
    """
    serializer_class = TransferSerializer
    permission_classes = [permissions.IsAuthenticated, IsRegularUser]

    def get_serializer_context(self):
        """Pass the request to the serializer for validation."""
        return {'request': self.request}

    @transaction.atomic
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        data = serializer.validated_data
        amount = data['amount']
        recipient_account_number = data['recipient_account_number']
        
        sender_account = Account.objects.select_for_update().get(user=request.user)
        
        recipient_account = Account.objects.select_for_update().get(
            account_number=recipient_account_number
        )

        sender_account.balance = F('balance') - amount
        recipient_account.balance = F('balance') + amount
        
        sender_account.save()
        recipient_account.save()
        
        sender_account.refresh_from_db()

        return Response(
            {
                "detail": "Transfer successful.",
                "sender_account": sender_account.account_number,
                "recipient_account": recipient_account.account_number,
                "amount_transferred": amount,
                "new_balance": sender_account.balance
            },
            status=status.HTTP_200_OK
        )
