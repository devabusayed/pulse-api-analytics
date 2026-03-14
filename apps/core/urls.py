"""
Core URLs
"""
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from apps.core.views import JWTLoginView, UserProfileView, APIKeyListCreateView, APIKeyRevokeView

urlpatterns = [
    path('token/', JWTLoginView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('me/', UserProfileView.as_view(), name='user_profile'),
    path('api-keys/', APIKeyListCreateView.as_view(), name='api_key_list_create'),
    path('api-keys/<int:pk>/revoke/', APIKeyRevokeView.as_view(), name='api_key_revoke'),
]
