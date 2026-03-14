from django.contrib import admin
from apps.core.models import APIKey


@admin.register(APIKey)
class APIKeyAdmin(admin.ModelAdmin):
    list_display = ['name', 'user', 'key_preview', 'is_active', 'last_used', 'created_at']
    list_filter = ['is_active']
    search_fields = ['name', 'user__username']

    def key_preview(self, obj):
        return f'{obj.key[:12]}...' if obj.key else '-'
    key_preview.short_description = 'Key'
