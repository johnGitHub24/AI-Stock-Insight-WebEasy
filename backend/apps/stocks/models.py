"""
股票相關模型
"""
from django.db import models


class Stock(models.Model):
    """股票基本資料"""
    code = models.CharField(max_length=10, unique=True, verbose_name='股票代碼')
    name = models.CharField(max_length=100, verbose_name='股票名稱')
    market = models.CharField(max_length=20, default='TW', verbose_name='市場')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='建立時間')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新時間')
    
    class Meta:
        verbose_name = '股票'
        verbose_name_plural = '股票'
        db_table = 'stocks'
        ordering = ['code']
    
    def __str__(self):
        return f"{self.code} - {self.name}"


class StockPrice(models.Model):
    """股價歷史資料"""
    stock = models.ForeignKey(Stock, on_delete=models.CASCADE, related_name='prices', verbose_name='股票')
    date = models.DateField(verbose_name='日期')
    open_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='開盤價')
    high_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='最高價')
    low_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='最低價')
    close_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='收盤價')
    volume = models.BigIntegerField(verbose_name='成交量')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='建立時間')
    
    class Meta:
        verbose_name = '股價資料'
        verbose_name_plural = '股價資料'
        db_table = 'stock_prices'
        unique_together = ['stock', 'date']
        ordering = ['-date']
        indexes = [
            models.Index(fields=['stock', '-date']),
        ]
    
    def __str__(self):
        return f"{self.stock.code} - {self.date}"


class TechnicalIndicator(models.Model):
    """技術指標"""
    stock = models.ForeignKey(Stock, on_delete=models.CASCADE, related_name='indicators', verbose_name='股票')
    date = models.DateField(verbose_name='日期')
    ma5 = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name='MA5')
    ma20 = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name='MA20')
    rsi = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name='RSI')
    macd = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name='MACD')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='建立時間')
    
    class Meta:
        verbose_name = '技術指標'
        verbose_name_plural = '技術指標'
        db_table = 'technical_indicators'
        unique_together = ['stock', 'date']
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.stock.code} - {self.date} - RSI: {self.rsi}"


class Prediction(models.Model):
    """模型預測結果"""
    PREDICTION_TYPES = [
        ('rf', 'Random Forest'),
        ('xgb', 'XGBoost'),
        ('lstm', 'LSTM'),
    ]
    
    stock = models.ForeignKey(Stock, on_delete=models.CASCADE, related_name='predictions', verbose_name='股票')
    date = models.DateField(verbose_name='預測日期')
    model_type = models.CharField(max_length=10, choices=PREDICTION_TYPES, verbose_name='模型類型')
    prediction = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='預測價格')
    confidence = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name='信心度')
    actual_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name='實際價格')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='建立時間')
    
    class Meta:
        verbose_name = '預測結果'
        verbose_name_plural = '預測結果'
        db_table = 'predictions'
        ordering = ['-date', '-created_at']
        indexes = [
            models.Index(fields=['stock', '-date']),
        ]
    
    def __str__(self):
        return f"{self.stock.code} - {self.date} - {self.get_model_type_display()}"





















