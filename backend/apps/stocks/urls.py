"""
股票相關 API 路由
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    StockViewSet, StockPriceViewSet,
    TechnicalIndicatorViewSet, PredictionViewSet
)

router = DefaultRouter()
router.register(r'stocks', StockViewSet, basename='stock')
router.register(r'prices', StockPriceViewSet, basename='price')
router.register(r'indicators', TechnicalIndicatorViewSet, basename='indicator')
router.register(r'predictions', PredictionViewSet, basename='prediction')

urlpatterns = [
    path('', include(router.urls)),
]





















