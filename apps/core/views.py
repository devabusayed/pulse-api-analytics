"""
Core API views - Auth, user, API key management
"""
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from apps.core.models import APIKey
from apps.core.serializers import UserSerializer, APIKeySerializer, APIKeyCreateSerializer


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)
        data['user'] = UserSerializer(self.user).data
        return data


class JWTLoginView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer


class UserProfileView(generics.RetrieveAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = UserSerializer

    def get_object(self):
        return self.request.user


class APIKeyListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = APIKey.objects.all()

    def get_serializer_class(self):
        return APIKeyCreateSerializer if self.request.method == 'POST' else APIKeySerializer

    def get_queryset(self):
        return APIKey.objects.filter(user=self.request.user)


class APIKeyRevokeView(generics.UpdateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = APIKey.objects.all()

    def get_queryset(self):
        return APIKey.objects.filter(user=self.request.user)

    def patch(self, request, pk):
        key = self.get_queryset().filter(pk=pk).first()
        if not key:
            return Response(status=status.HTTP_404_NOT_FOUND)
        key.is_active = False
        key.save()
        return Response({'status': 'revoked'})
