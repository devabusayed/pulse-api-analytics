"""
Analytics models - Track API requests, endpoints, and usage metrics
"""
from django.conf import settings
from django.db import models


class APIEndpoint(models.Model):
    """Track registered API endpoints for grouping and analysis."""
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='endpoints')
    path = models.CharField(max_length=500, db_index=True)
    method = models.CharField(max_length=10, default='GET')
    name = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'API Endpoint'
        unique_together = [['user', 'path', 'method']]
        ordering = ['path', 'method']

    def __str__(self):
        return f'{self.method} {self.path}'


class APIRequest(models.Model):
    """Log individual API requests for analytics and debugging."""
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True, related_name='api_requests')
    path = models.CharField(max_length=500, db_index=True)
    method = models.CharField(max_length=10, db_index=True)
    status_code = models.PositiveIntegerField(null=True, blank=True)
    response_time_ms = models.PositiveIntegerField(null=True, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        verbose_name = 'API Request'
        verbose_name_plural = 'API Requests'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['path', 'method']),
        ]


class UsageSummary(models.Model):
    """Aggregated usage stats per day - for fast dashboard queries."""
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='usage_summaries')
    date = models.DateField(db_index=True)
    total_requests = models.PositiveIntegerField(default=0)
    success_count = models.PositiveIntegerField(default=0)
    error_count = models.PositiveIntegerField(default=0)
    avg_response_time_ms = models.FloatField(null=True, blank=True)

    class Meta:
        verbose_name = 'Usage Summary'
        unique_together = [['user', 'date']]
        ordering = ['-date']
