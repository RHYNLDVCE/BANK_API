# core/views/user.py

from rest_framework import generics, permissions,status
from core.models import User
from rest_framework.response import Response
from core.serializers import UserSerializer
from core.permissions import IsStaffUser

class CreateUserView(generics.CreateAPIView):
    """Create a new user in the system"""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    # We set AllowAny so that unauthenticated users
    # can access this endpoint to create an account.
    permission_classes = [permissions.AllowAny]

class UserLookupView(generics.GenericAPIView):
    """Staff-only endpoint to look up a user's ID by email."""
    permission_classes = [permissions.IsAuthenticated, IsStaffUser]
    
    def get(self, request, *args, **kwargs):
        email = request.query_params.get('email', None)
        if not email:
            return Response({"detail": "Email parameter is required."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            # __iexact performs a case-insensitive search
            user = User.objects.get(email__iexact=email)
        except User.DoesNotExist:
            return Response({"detail": "User not found."}, status=status.HTTP_404_NOT_FOUND)
        
        # Return only the necessary details: id and name
        return Response({
            "id": user.pk,
            "email": user.email,
            "full_name": f"{user.first_name} {user.last_name}",
            "user_type": user.user_type
        })