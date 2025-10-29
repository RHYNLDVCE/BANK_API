# core/serializers/user.py

from rest_framework import serializers
from core.models import User

class UserSerializer(serializers.ModelSerializer):
    """Serializer for the user object"""

    class Meta:
        model = User
        fields = (
            "id",
            "email",
            "password",
            "first_name",
            "last_name",
            "user_type",
        )
        extra_kwargs = {
                    "password": {
                        "write_only": True,
                        "min_length": 8,
                        "style": {"input_type": "password"},
                    },
                    # --- Add this line ---
                    "user_type": {"read_only": True},
                }
    def create(self, validated_data):
        """
        Create and return a new user with an encrypted password.
        """
        # We use our custom user manager's create_user method
        # This correctly handles password hashing
        return User.objects.create_user(**validated_data)