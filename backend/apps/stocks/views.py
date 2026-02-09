"""
股票相關視圖
"""
from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Stock, StockPrice, TechnicalIndicator, Prediction
from .serializers import (
    StockSerializer, StockPriceSerializer,
    TechnicalIndicatorSerializer, PredictionSerializer
)


class StockViewSet(viewsets.ModelViewSet):
    """股票 ViewSet"""
    queryset = Stock.objects.all()
    serializer_class = StockSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['code', 'name']
    ordering_fields = ['code', 'name', 'created_at']
    ordering = ['code']
    
    @action(detail=True, methods=['get'])
    def prices(self, request, pk=None):
        """取得股票價格資料"""
        stock = self.get_object()
        prices = stock.prices.all()[:100]  # 最近 100 筆
        serializer = StockPriceSerializer(prices, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def indicators(self, request, pk=None):
        """取得技術指標"""
        stock = self.get_object()
        indicators = stock.indicators.all()[:100]  # 最近 100 筆
        serializer = TechnicalIndicatorSerializer(indicators, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def predictions(self, request, pk=None):
        """取得預測結果"""
        stock = self.get_object()
        predictions = stock.predictions.all()[:50]  # 最近 50 筆
        serializer = PredictionSerializer(predictions, many=True)
        return Response(serializer.data)


class StockPriceViewSet(viewsets.ReadOnlyModelViewSet):
    """股價 ViewSet（只讀）"""
    queryset = StockPrice.objects.select_related('stock').all()
    serializer_class = StockPriceSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['stock', 'date']
    ordering_fields = ['date']
    ordering = ['-date']


class TechnicalIndicatorViewSet(viewsets.ReadOnlyModelViewSet):
    """技術指標 ViewSet（只讀）"""
    queryset = TechnicalIndicator.objects.select_related('stock').all()
    serializer_class = TechnicalIndicatorSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['stock', 'date']
    ordering_fields = ['date']
    ordering = ['-date']


class PredictionViewSet(viewsets.ReadOnlyModelViewSet):
    """預測結果 ViewSet（只讀）"""
    queryset = Prediction.objects.select_related('stock').all()
    serializer_class = PredictionSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['stock', 'date', 'model_type']
    ordering_fields = ['date', 'created_at']
    ordering = ['-date', '-created_at']





















