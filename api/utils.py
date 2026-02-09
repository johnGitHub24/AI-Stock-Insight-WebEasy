"""
FastAPI 工具函數
"""
import numpy as np
from typing import List, Optional


def calculate_ma(prices: List[float], period: int) -> Optional[float]:
    """計算移動平均線（MA）"""
    if len(prices) < period:
        return None
    return sum(prices[-period:]) / period


def calculate_rsi(prices: List[float], period: int = 14) -> Optional[float]:
    """計算相對強弱指標（RSI）"""
    if len(prices) < period + 1:
        return None
    
    gains = []
    losses = []
    
    for i in range(1, len(prices)):
        change = prices[i] - prices[i-1]
        if change > 0:
            gains.append(change)
            losses.append(0)
        else:
            gains.append(0)
            losses.append(abs(change))
    
    if len(gains) < period:
        return None
    
    avg_gain = sum(gains[-period:]) / period
    avg_loss = sum(losses[-period:]) / period
    
    if avg_loss == 0:
        return 100.0
    
    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))
    
    return round(rsi, 2)


def calculate_macd(prices: List[float], fast: int = 12, slow: int = 26, signal: int = 9) -> Optional[float]:
    """計算 MACD 指標"""
    if len(prices) < slow:
        return None
    
    # 簡化版 EMA 計算
    def ema(data: List[float], period: int) -> float:
        multiplier = 2 / (period + 1)
        ema_value = data[0]
        for price in data[1:]:
            ema_value = (price * multiplier) + (ema_value * (1 - multiplier))
        return ema_value
    
    if len(prices) < slow:
        return None
    
    fast_ema = ema(prices[-fast:], fast)
    slow_ema = ema(prices[-slow:], slow)
    macd = fast_ema - slow_ema
    
    return round(macd, 2)


def predict_price_simple(prices: List[float], model_type: str = "lstm") -> float:
    """
    簡單的價格預測（模擬）
    實際應用中應該載入訓練好的模型
    """
    if not prices:
        return 500.0
    
    latest_price = prices[-1]
    
    # 計算趨勢
    if len(prices) >= 5:
        recent_trend = (prices[-1] - prices[-5]) / prices[-5]
    else:
        recent_trend = 0
    
    # 根據模型類型調整預測
    if model_type == "lstm":
        # LSTM 傾向於預測趨勢延續
        prediction = latest_price * (1 + recent_trend * 0.5)
    elif model_type == "rf":
        # Random Forest 傾向於均值回歸
        avg_price = sum(prices[-20:]) / min(20, len(prices))
        prediction = latest_price * 0.7 + avg_price * 0.3
    elif model_type == "xgb":
        # XGBoost 傾向於跟隨趨勢
        prediction = latest_price * (1 + recent_trend * 0.3)
    else:
        prediction = latest_price
    
    return round(prediction, 2)


def calculate_confidence(prices: List[float], prediction: float) -> float:
    """計算預測信心度（基於價格波動）"""
    if len(prices) < 10:
        return 0.5
    
    # 計算波動率
    returns = [(prices[i] - prices[i-1]) / prices[i-1] for i in range(1, len(prices))]
    volatility = np.std(returns) if returns else 0.02
    
    # 波動率越低，信心度越高
    confidence = max(0.5, min(0.95, 1 - volatility * 10))
    
    return round(confidence, 2)





















