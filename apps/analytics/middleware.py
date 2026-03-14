"""
Request Logging Middleware - Captures API requests for analytics
"""
import time
from django.utils.deprecation import MiddlewareMixin
from apps.analytics.models import APIRequest


class RequestLoggingMiddleware(MiddlewareMixin):
    """Log API requests to /api/ paths for analytics."""
    API_PREFIX = '/api/'

    def process_request(self, request):
        request._analytics_start = time.perf_counter()
        return None

    def process_response(self, request, response):
        if not request.path.startswith(self.API_PREFIX) or request.path.startswith('/api/schema') or request.path.startswith('/api/docs'):
            return response

        start = getattr(request, '_analytics_start', None)
        response_time_ms = int((time.perf_counter() - start) * 1000) if start else None

        if hasattr(request, 'user') and request.user.is_authenticated:
            APIRequest.objects.create(
                user=request.user,
                path=request.path,
                method=request.method,
                status_code=response.status_code,
                response_time_ms=response_time_ms,
                ip_address=self._get_client_ip(request),
                user_agent=request.META.get('HTTP_USER_AGENT', '')[:500],
            )
        return response

    def _get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            return x_forwarded_for.split(',')[0].strip()
        return request.META.get('REMOTE_ADDR')
