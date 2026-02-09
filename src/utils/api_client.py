"""
API 客戶端工具
用於 Streamlit 和 Django 呼叫 FastAPI 服務
"""
import requests
from typing import Optional, Dict, Any
from django.conf import settings


class FastAPIClient:
    """FastAPI 服務客戶端"""
    
    def __init__(self, base_url: Optional[str] = None):
        self.base_url = base_url or getattr(settings, 'FASTAPI_BASE_URL', 'http://localhost:8001')
    
    def health_check(self) -> Dict[str, Any]:
        """健康檢查"""
        try:
            response = requests.get(f"{self.base_url}/health", timeout=5)
            return {
                'status': 'ok' if response.status_code == 200 else 'error',
                'data': response.json() if response.status_code == 200 else None
            }
        except Exception as e:
            return {'status': 'error', 'error': str(e)}
    
    def predict_stock(self, stock_code: str, model_type: str = "lstm", days: int = 1) -> Optional[Dict[str, Any]]:
        """股票預測"""
        try:
            response = requests.post(
                f"{self.base_url}/api/v1/predict",
                json={
                    "stock_code": stock_code,
                    "model_type": model_type,
                    "days": days
                },
                timeout=10
            )
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"預測錯誤: {e}")
            return None
    
    def calculate_indicators(self, stock_code: str, prices: list) -> Optional[Dict[str, Any]]:
        """計算技術指標"""
        try:
            response = requests.post(
                f"{self.base_url}/api/v1/indicators",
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
            print(f"計算技術指標錯誤: {e}")
            return None
    
    def list_models(self) -> Optional[Dict[str, Any]]:
        """列出可用模型"""
        try:
            response = requests.get(f"{self.base_url}/api/v1/models", timeout=5)
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"取得模型列表錯誤: {e}")
            return None





















