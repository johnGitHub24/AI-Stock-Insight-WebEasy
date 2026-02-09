"""
股票管理後台
"""
from django.contrib import admin
from .models import Stock, StockPrice, TechnicalIndicator, Prediction


@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'market', 'created_at')
    search_fields = ('code', 'name')
    list_filter = ('market', 'created_at')


@admin.register(StockPrice)
class StockPriceAdmin(admin.ModelAdmin):
    list_display = ('stock', 'date', 'close_price', 'volume')
    list_filter = ('date', 'stock')
    search_fields = ('stock__code', 'stock__name')
    date_hierarchy = 'date'


@admin.register(TechnicalIndicator)
class TechnicalIndicatorAdmin(admin.ModelAdmin):
    list_display = ('stock', 'date', 'ma5', 'ma20', 'rsi', 'macd')
    list_filter = ('date', 'stock')
    search_fields = ('stock__code', 'stock__name')
    date_hierarchy = 'date'


@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display = ('stock', 'date', 'model_type', 'prediction', 'confidence', 'actual_price')
    list_filter = ('model_type', 'date', 'stock')
    search_fields = ('stock__code', 'stock__name')
    date_hierarchy = 'date'





















