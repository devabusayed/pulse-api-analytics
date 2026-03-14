"""
Analytics serializers
"""
from rest_framework import serializers
from apps.analytics.models import APIRequest, APIEndpoint, UsageSummary


class APIRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = APIRequest
        fields = ['id', 'path', 'method', 'status_code', 'response_time_ms', 'created_at']


class APIEndpointSerializer(serializers.ModelSerializer):
    class Meta:
        model = APIEndpoint
        fields = ['id', 'path', 'method', 'name', 'created_at']


class UsageSummarySerializer(serializers.ModelSerializer):
    class Meta:
        model = UsageSummary
        fields = ['date', 'total_requests', 'success_count', 'error_count', 'avg_response_time_ms']


class DashboardStatsSerializer(serializers.Serializer):
    total_requests_today = serializers.IntegerField()
    avg_response_time_ms = serializers.FloatField(allow_null=True)
    success_rate = serializers.FloatField()
    top_endpoints = serializers.ListField(child=serializers.DictField())
