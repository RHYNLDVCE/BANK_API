# core/views/auth.py

from rest_framework import permissions
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.serializers import AuthTokenSerializer
from rest_framework.settings import api_settings
from rest_framework import serializers
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.response import Response

class CustomAuthTokenSerializer(AuthTokenSerializer):
    """Serializer for the user authentication object, using email."""
    # We override the default 'username' field to be 'email'.
    username = None  # We don't use username
    email = serializers.EmailField(
        label="Email",
        write_only=True
    )

    def validate(self, attrs):
        # We must pop 'email' and move it to 'username'
        # before calling the parent's validate method,
        # as the parent class only understands 'username'.
        attrs['username'] = attrs.pop('email')
        return super().validate(attrs)


class CreateTokenView(ObtainAuthToken):
    """Create a new auth token for a user."""
    # Tell the view to use our custom serializer
    serializer_class = CustomAuthTokenSerializer
    # This ensures the view shows up in the browsable API
    renderer_classes = api_settings.DEFAULT_RENDERER_CLASSES
    # Allow any user (even unauthenticated) to access this endpoint
    permission_classes = [permissions.AllowAny]

    # --- ADD THIS NEW METHOD ---
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        token, created = Token.objects.get_or_create(user=user)
        
        # This is the new part:
        return Response({
            'token': token.key,
            'user_id': user.pk,
            'email': user.email,
            'user_type': user.user_type
        }, status=status.HTTP_200_OK)