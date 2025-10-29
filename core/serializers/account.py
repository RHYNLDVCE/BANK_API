# core/serializers/account.py

from rest_framework import serializers
from core.models import Account

class AccountSerializer(serializers.ModelSerializer):
    """Serializer for bank account objects"""

    class Meta:
        model = Account
        fields = ("user", "account_number", "balance", "created_at")
        # --- MODIFIED: REMOVE 'user' from read_only_fields ---
        read_only_fields = ("account_number", "balance", "created_at")
        # The 'user' field is writable so staff can assign the account