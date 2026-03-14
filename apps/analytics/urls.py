"""
Analytics URLs
"""
from django.urls import path
from apps.analytics.views import (
    DashboardView,
    APIRequestListView,
    APIEndpointListCreateView,
    UsageSummaryView,
)

urlpatterns = [
    path('dashboard/', DashboardView.as_view(), name='analytics_dashboard'),
    path('requests/', APIRequestListView.as_view(), name='request_list'),
    path('endpoints/', APIEndpointListCreateView.as_view(), name='endpoint_list_create'),
    path('usage/', UsageSummaryView.as_view(), name='usage_summary'),
]
