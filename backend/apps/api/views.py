"""
API 整合視圖（與 FastAPI 服務整合）
"""
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.conf import settings
import requests


@api_view(['GET'])
@permission_classes([AllowAny])
def health_check(request):
    """健康檢查"""
    return Response({
        'status': 'ok',
        'service': 'Django Backend',
        'version': '1.0.0'
    })


@api_view(['GET'])
@permission_classes([AllowAny])
def fastapi_status(request):
    """檢查 FastAPI 服務狀態"""
    try:
        response = requests.get(f"{settings.FASTAPI_BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            return Response({
                'status': 'ok',
                'fastapi_service': 'connected',
                'data': response.json()
            })
        else:
            return Response({
                'status': 'error',
                'fastapi_service': 'unavailable',
                'error': f"Status code: {response.status_code}"
            }, status=503)
    except requests.exceptions.RequestException as e:
        return Response({
            'status': 'error',
            'fastapi_service': 'unavailable',
            'error': str(e)
        }, status=503)





















