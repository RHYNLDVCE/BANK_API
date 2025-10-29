# core/models/account.py

import random  # <-- Import random
from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator
from decimal import Decimal

# This is the function that will generate our random number
def generate_account_number():
    while True:
        # Generate a random 9-digit number
        number = random.randint(100_000_000, 999_999_999)
        # Check if an account with this number already exists
        if not Account.objects.filter(account_number=number).exists():
            return number

class Account(models.Model):
    # This links the Account to our User model
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="accounts")
    
    # --- THIS IS THE MODIFIED FIELD ---
    # We change it from UUIDField to PositiveIntegerField
    account_number = models.PositiveIntegerField(
        unique=True,
        editable=False,
        default=generate_account_number # <--- We call our new function
    )
    # ----------------------------------
    
    # We use DecimalField for money to avoid floating-point rounding errors.
    balance = models.DecimalField(
        max_digits=12,         # e.g., 9,999,999,999.99
        decimal_places=2,      # Stores up to 2 decimal places
        default=Decimal("0.00"),
        validators=[MinValueValidator(Decimal("0.00"))] # Ensures balance can't go negative
    )
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # This gives a nice readable name in the admin panel
        # We format it to always show 9 digits, adding leading zeros if needed
        return f"{self.user.email} - {self.account_number:09d}"