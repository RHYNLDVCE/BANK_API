# core/serializers/transaction.py

from rest_framework import serializers
from decimal import Decimal
from django.core.validators import MinValueValidator, MaxValueValidator
from core.models import Account  # <-- 1. ADD THIS IMPORT

class DepositSerializer(serializers.Serializer):
    """
    Serializer for handling deposits.
    """
    account_number = serializers.IntegerField(
        validators=[
            MinValueValidator(100_000_000),
            MaxValueValidator(999_999_999)
        ]
    )
    amount = serializers.DecimalField(
        max_digits=12, 
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))] 
    )

    
class WithdrawSerializer(serializers.Serializer):
    """
    Serializer for handling withdrawals.
    """
    amount = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))]
    )

    def validate_amount(self, value):
        """
        Check that the user has enough balance to withdraw.
        We get the user from the 'context' passed by the view.
        """
        user = self.context['request'].user
        account = user.accounts.first() # Get the user's first account

        if value > account.balance:
            raise serializers.ValidationError(
                "Insufficient funds. You cannot withdraw more than your current balance."
            )
        return value

# --- 2. ADD THIS NEW CLASS ---

class TransferSerializer(serializers.Serializer):
    """
    Serializer for handling user-to-user transfers.
    """
    amount = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))]
    )
    recipient_account_number = serializers.IntegerField(
        validators=[
            MinValueValidator(100_000_000),
            MaxValueValidator(999_999_999)
        ]
    )

    def validate_amount(self, value):
        """
        Check that the sender has enough balance to transfer.
        """
        user = self.context['request'].user
        account = user.accounts.first()

        if value > account.balance:
            raise serializers.ValidationError("Insufficient funds for this transfer.")
        return value

    def validate(self, data):
        """
        Check that the recipient account exists and is not the sender's own account.
        """
        user = self.context['request'].user
        sender_account = user.accounts.first()
        recipient_account_number = data['recipient_account_number']

        # Check 1: User cannot transfer to themselves
        if sender_account.account_number == recipient_account_number:
            raise serializers.ValidationError("You cannot transfer money to your own account.")
        
        # Check 2: Recipient account must exist
        try:
            Account.objects.get(account_number=recipient_account_number)
        except Account.DoesNotExist:
            raise serializers.ValidationError("The recipient account number is invalid.")
        
        return data