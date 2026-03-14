"""
API Key Authentication for REST Framework
"""
from rest_framework import authentication
from apps.core.models import APIKey
from django.utils import timezone


class APIKeyAuthentication(authentication.BaseAuthentication):
    """Authenticate requests using X-API-Key header."""
    keyword = 'Api-Key'

    def authenticate(self, request):
        api_key = request.headers.get('X-API-Key') or request.GET.get('api_key')
        if not api_key:
            return None

        if api_key.startswith('pk_'):
            try:
                key_obj = APIKey.objects.select_related('user').get(key=api_key, is_active=True)
                key_obj.last_used = timezone.now()
                key_obj.save(update_fields=['last_used'])
                return (key_obj.user, key_obj)
            except APIKey.DoesNotExist:
                pass
        return None
