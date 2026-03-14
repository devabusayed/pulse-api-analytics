"""
Analytics API views - Request logs, dashboard, usage stats
"""
from django.db.models import Count, Avg
from django.utils import timezone
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from django_filters.rest_framework import DjangoFilterBackend

from apps.analytics.models import APIRequest, APIEndpoint, UsageSummary
from apps.analytics.serializers import (
    APIRequestSerializer,
    APIEndpointSerializer,
    UsageSummarySerializer,
    DashboardStatsSerializer,
)


class DashboardView(APIView):
    """Aggregated stats for the current user's API usage."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        today = timezone.now().date()
        qs = APIRequest.objects.filter(user=request.user, created_at__date=today)

        total = qs.count()
        success = qs.filter(status_code__gte=200, status_code__lt=300).count()
        success_rate = (success / total * 100) if total else 0
        avg_time = qs.aggregate(avg=Avg('response_time_ms'))['avg']

        top = (
            APIRequest.objects.filter(user=request.user, created_at__date=today)
            .values('path', 'method')
            .annotate(count=Count('id'))
            .order_by('-count')[:5]
        )

        data = {
            'total_requests_today': total,
            'avg_response_time_ms': round(avg_time, 2) if avg_time else None,
            'success_rate': round(success_rate, 2),
            'top_endpoints': list(top),
        }
        serializer = DashboardStatsSerializer(data)
        return Response(serializer.data)


class APIRequestListView(generics.ListAPIView):
    """List API requests with filtering."""
    permission_classes = [IsAuthenticated]
    serializer_class = APIRequestSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['path', 'method', 'status_code']

    def get_queryset(self):
        return APIRequest.objects.filter(user=self.request.user).order_by('-created_at')


class APIEndpointListCreateView(generics.ListCreateAPIView):
    """Register and list tracked endpoints."""
    permission_classes = [IsAuthenticated]
    serializer_class = APIEndpointSerializer
    queryset = APIEndpoint.objects.all()

    def get_queryset(self):
        return APIEndpoint.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class UsageSummaryView(generics.ListAPIView):
    """Daily usage summaries."""
    permission_classes = [IsAuthenticated]
    serializer_class = UsageSummarySerializer

    def get_queryset(self):
        return UsageSummary.objects.filter(user=self.request.user).order_by('-date')
