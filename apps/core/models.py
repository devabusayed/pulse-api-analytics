"""
Core models - User extensions and API Keys
"""
import secrets
from django.conf import settings
from django.db import models


class APIKey(models.Model):
    """API Key for programmatic access - supports rate limiting per key."""
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='api_keys')
    name = models.CharField(max_length=100)
    key = models.CharField(max_length=64, unique=True, editable=False, db_index=True)
    is_active = models.BooleanField(default=True)
    last_used = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'API Key'
        verbose_name_plural = 'API Keys'
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.key:
            self.key = f'pk_{secrets.token_urlsafe(32)}'
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.name} ({self.key[:12]}...)'
