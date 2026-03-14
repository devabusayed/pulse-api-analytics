from django.contrib import admin
from apps.analytics.models import APIRequest, APIEndpoint, UsageSummary


@admin.register(APIRequest)
class APIRequestAdmin(admin.ModelAdmin):
    list_display = ['path', 'method', 'status_code', 'response_time_ms', 'user', 'created_at']
    list_filter = ['method', 'status_code', 'created_at']
    search_fields = ['path', 'user__username']
    readonly_fields = ['user', 'path', 'method', 'status_code', 'response_time_ms', 'ip_address', 'user_agent', 'created_at']


@admin.register(APIEndpoint)
class APIEndpointAdmin(admin.ModelAdmin):
    list_display = ['path', 'method', 'name', 'user', 'created_at']


@admin.register(UsageSummary)
class UsageSummaryAdmin(admin.ModelAdmin):
    list_display = ['user', 'date', 'total_requests', 'success_count', 'error_count', 'avg_response_time_ms']
