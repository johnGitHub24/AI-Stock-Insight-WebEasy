"""
建立測試資料的管理命令
使用方法: python manage.py create_test_data
"""
from django.core.management.base import BaseCommand
from apps.stocks.models import Stock, StockPrice, TechnicalIndicator, Prediction
from datetime import datetime, timedelta
import random
import decimal


class Command(BaseCommand):
    help = '建立測試資料（股票、股價、技術指標、預測）'

    def add_arguments(self, parser):
        parser.add_argument(
            '--stock-code',
            type=str,
            default='2330',
            help='股票代碼（預設：2330）',
        )
        parser.add_argument(
            '--days',
            type=int,
            default=100,
            help='產生多少天的資料（預設：100）',
        )

    def handle(self, *args, **options):
        stock_code = options['stock_code']
        days = options['days']
        
        self.stdout.write(self.style.SUCCESS(f'開始建立測試資料：{stock_code}，{days} 天'))
        
        # 建立或取得股票
        stock, created = Stock.objects.get_or_create(
            code=stock_code,
            defaults={
                'name': f'{stock_code} 測試股票',
                'market': 'TW'
            }
        )
        
        if created:
            self.stdout.write(self.style.SUCCESS(f'✓ 建立股票：{stock_code}'))
        else:
            self.stdout.write(self.style.WARNING(f'✓ 股票已存在：{stock_code}'))
        
        # 產生股價資料
        base_price = 500.0
        prices_created = 0
        
        # 刪除現有資料（可選）
        StockPrice.objects.filter(stock=stock).delete()
        TechnicalIndicator.objects.filter(stock=stock).delete()
        Prediction.objects.filter(stock=stock).delete()
        
        prices_list = []
        
        for i in range(days):
            date = datetime.now().date() - timedelta(days=days - i - 1)
            
            # 模擬股價波動
            change = random.uniform(-0.05, 0.05)  # ±5% 波動
            base_price = base_price * (1 + change)
            
            open_price = base_price * random.uniform(0.98, 1.02)
            high_price = max(open_price, base_price) * random.uniform(1.0, 1.03)
            low_price = min(open_price, base_price) * random.uniform(0.97, 1.0)
            close_price = base_price
            volume = random.randint(1000000, 10000000)
            
            price, created = StockPrice.objects.get_or_create(
                stock=stock,
                date=date,
                defaults={
                    'open_price': decimal.Decimal(str(round(open_price, 2))),
                    'high_price': decimal.Decimal(str(round(high_price, 2))),
                    'low_price': decimal.Decimal(str(round(low_price, 2))),
                    'close_price': decimal.Decimal(str(round(close_price, 2))),
                    'volume': volume
                }
            )
            
            if created:
                prices_created += 1
                prices_list.append(float(close_price))
        
        self.stdout.write(self.style.SUCCESS(f'✓ 建立 {prices_created} 筆股價資料'))
        
        # 計算技術指標
        indicators_created = 0
        
        for i in range(20, len(prices_list)):  # 從第 20 天開始計算（需要足夠資料）
            date = datetime.now().date() - timedelta(days=len(prices_list) - i - 1)
            price_window = prices_list[max(0, i-19):i+1]
            
            ma5 = sum(price_window[-5:]) / min(5, len(price_window[-5:])) if len(price_window) >= 5 else None
            ma20 = sum(price_window) / len(price_window) if len(price_window) >= 20 else None
            
            # 簡化 RSI 計算
            if len(price_window) >= 14:
                gains = [max(0, price_window[j] - price_window[j-1]) for j in range(1, len(price_window))]
                losses = [max(0, price_window[j-1] - price_window[j]) for j in range(1, len(price_window))]
                avg_gain = sum(gains[-14:]) / 14 if len(gains) >= 14 else 0
                avg_loss = sum(losses[-14:]) / 14 if len(losses) >= 14 else 0
                rsi = 100 - (100 / (1 + (avg_gain / avg_loss if avg_loss > 0 else 1)))
            else:
                rsi = None
            
            # 簡化 MACD 計算
            if len(price_window) >= 26:
                ema12 = sum(price_window[-12:]) / 12
                ema26 = sum(price_window[-26:]) / 26
                macd = ema12 - ema26
            else:
                macd = None
            
            indicator, created = TechnicalIndicator.objects.get_or_create(
                stock=stock,
                date=date,
                defaults={
                    'ma5': decimal.Decimal(str(round(ma5, 2))) if ma5 else None,
                    'ma20': decimal.Decimal(str(round(ma20, 2))) if ma20 else None,
                    'rsi': decimal.Decimal(str(round(rsi, 2))) if rsi else None,
                    'macd': decimal.Decimal(str(round(macd, 2))) if macd else None,
                }
            )
            
            if created:
                indicators_created += 1
        
        self.stdout.write(self.style.SUCCESS(f'✓ 建立 {indicators_created} 筆技術指標資料'))
        
        # 產生預測資料
        predictions_created = 0
        
        for i in range(10):  # 產生 10 筆預測
            date = datetime.now().date() + timedelta(days=i+1)
            model_types = ['lstm', 'rf', 'xgb']
            
            for model_type in model_types:
                # 基於最新價格預測
                latest_price = prices_list[-1] if prices_list else 500.0
                prediction_value = latest_price * random.uniform(0.95, 1.05)
                confidence = random.uniform(0.7, 0.95)
                
                prediction, created = Prediction.objects.get_or_create(
                    stock=stock,
                    date=date,
                    model_type=model_type,
                    defaults={
                        'prediction': decimal.Decimal(str(round(prediction_value, 2))),
                        'confidence': decimal.Decimal(str(round(confidence, 2))),
                    }
                )
                
                if created:
                    predictions_created += 1
        
        self.stdout.write(self.style.SUCCESS(f'✓ 建立 {predictions_created} 筆預測資料'))
        
        self.stdout.write(self.style.SUCCESS(f'\n✅ 測試資料建立完成！'))
        self.stdout.write(self.style.SUCCESS(f'   股票代碼：{stock_code}'))
        self.stdout.write(self.style.SUCCESS(f'   股價資料：{prices_created} 筆'))
        self.stdout.write(self.style.SUCCESS(f'   技術指標：{indicators_created} 筆'))
        self.stdout.write(self.style.SUCCESS(f'   預測資料：{predictions_created} 筆'))





















