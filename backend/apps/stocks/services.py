"""
股票服務層
處理業務邏輯
"""
from typing import Optional, List
from django.conf import settings
import requests
from .models import Stock, StockPrice, TechnicalIndicator, Prediction


class StockService:
    """股票服務"""
    
    @staticmethod
    def get_or_create_stock(code: str, name: str = None, market: str = 'TW') -> Stock:
        """取得或建立股票"""
        stock, created = Stock.objects.get_or_create(
            code=code,
            defaults={
                'name': name or f'{code} 股票',
                'market': market
            }
        )
        return stock
    
    @staticmethod
    def get_latest_price(stock: Stock) -> Optional[StockPrice]:
        """取得最新股價"""
        return StockPrice.objects.filter(stock=stock).order_by('-date').first()
    
    @staticmethod
    def get_price_history(stock: Stock, days: int = 100) -> List[StockPrice]:
        """取得股價歷史"""
        return list(StockPrice.objects.filter(stock=stock).order_by('-date')[:days])
    
    @staticmethod
    def get_latest_indicator(stock: Stock) -> Optional[TechnicalIndicator]:
        """取得最新技術指標"""
        return TechnicalIndicator.objects.filter(stock=stock).order_by('-date').first()
    
    @staticmethod
    def get_latest_predictions(stock: Stock, limit: int = 10) -> List[Prediction]:
        """取得最新預測"""
        return list(Prediction.objects.filter(stock=stock).order_by('-date', '-created_at')[:limit])
    
    @staticmethod
    def create_prediction_from_api(stock: Stock, date, model_type: str, prediction_data: dict) -> Prediction:
        """從 API 結果建立預測記錄"""
        prediction = Prediction.objects.create(
            stock=stock,
            date=date,
            model_type=model_type,
            prediction=prediction_data.get('prediction', 0),
            confidence=prediction_data.get('confidence'),
        )
        return prediction


class FastAPIService:
    """FastAPI 服務整合"""
    
    @staticmethod
    def get_prediction(stock_code: str, model_type: str = "lstm") -> Optional[dict]:
        """取得預測結果"""
        try:
            response = requests.post(
                f"{settings.FASTAPI_BASE_URL}/api/v1/predict",
                json={
                    "stock_code": stock_code,
                    "model_type": model_type,
                    "days": 1
                },
                timeout=10
            )
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"FastAPI 預測錯誤: {e}")
            return None
    
    @staticmethod
    def calculate_indicators(stock_code: str, prices: List[float]) -> Optional[dict]:
        """計算技術指標"""
        try:
            response = requests.post(
                f"{settings.FASTAPI_BASE_URL}/api/v1/indicators",
                json={
                    "stock_code": stock_code,
                    "prices": prices
                },
                timeout=10
            )
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"FastAPI 技術指標計算錯誤: {e}")
            return None





















