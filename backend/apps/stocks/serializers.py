"""
股票相關序列化器
"""
from rest_framework import serializers
from .models import Stock, StockPrice, TechnicalIndicator, Prediction


class StockSerializer(serializers.ModelSerializer):
    """股票序列化器"""
    class Meta:
        model = Stock
        fields = '__all__'


class StockPriceSerializer(serializers.ModelSerializer):
    """股價序列化器"""
    stock_code = serializers.CharField(source='stock.code', read_only=True)
    stock_name = serializers.CharField(source='stock.name', read_only=True)
    
    class Meta:
        model = StockPrice
        fields = '__all__'


class TechnicalIndicatorSerializer(serializers.ModelSerializer):
    """技術指標序列化器"""
    stock_code = serializers.CharField(source='stock.code', read_only=True)
    
    class Meta:
        model = TechnicalIndicator
        fields = '__all__'


class PredictionSerializer(serializers.ModelSerializer):
    """預測結果序列化器"""
    stock_code = serializers.CharField(source='stock.code', read_only=True)
    stock_name = serializers.CharField(source='stock.name', read_only=True)
    model_type_display = serializers.CharField(source='get_model_type_display', read_only=True)
    
    class Meta:
        model = Prediction
        fields = '__all__'





















