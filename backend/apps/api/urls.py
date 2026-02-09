"""
API 整合路由
"""
from django.urls import path
from .views import health_check, fastapi_status

urlpatterns = [
    path('health/', health_check, name='health'),
    path('fastapi/status/', fastapi_status, name='fastapi-status'),
]





















