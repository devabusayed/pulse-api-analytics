"""
Core serializers
"""
from rest_framework import serializers
from django.contrib.auth import get_user_model
from apps.core.models import APIKey

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'date_joined']
        read_only_fields = fields


class APIKeySerializer(serializers.ModelSerializer):
    key_display = serializers.SerializerMethodField()

    class Meta:
        model = APIKey
        fields = ['id', 'name', 'key_display', 'is_active', 'last_used', 'created_at']
        read_only_fields = ['key_display', 'last_used', 'created_at']

    def get_key_display(self, obj):
        if obj.key:
            return f'{obj.key[:12]}...'
        return ''

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class APIKeyCreateSerializer(APIKeySerializer):
    """Exposes full key only on creation - store it, it won't be shown again!"""
    key = serializers.CharField(read_only=True)

    class Meta(APIKeySerializer.Meta):
        fields = ['id', 'name', 'key', 'key_display', 'is_active', 'created_at']
