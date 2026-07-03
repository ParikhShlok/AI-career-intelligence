from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.accounts.serializers import (
    LoginSerializer,
    RegisterSerializer,
    UserSerializer,
    build_token_response,
)


class RegisterView(generics.CreateAPIView):
    """Create a user account and return JWT tokens."""

    authentication_classes = []
    permission_classes = [permissions.AllowAny]
    serializer_class = RegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(build_token_response(user), status=status.HTTP_201_CREATED)


class LoginView(APIView):
    """Authenticate a user and return JWT tokens."""

    authentication_classes = []
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        return Response(build_token_response(serializer.validated_data["user"]))


class ProfileView(generics.RetrieveUpdateAPIView):
    """Read or update the authenticated user's career profile."""

    serializer_class = UserSerializer

    def get_object(self):
        return self.request.user

