"""
FastAPI AI 服務主程式
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import os
from dotenv import load_dotenv
from utils import (
    calculate_ma, calculate_rsi, calculate_macd,
    predict_price_simple, calculate_confidence
)

load_dotenv()

app = FastAPI(
    title="AI Stock Insight API",
    description="AI 模型推論服務 API",
    version="1.0.0"
)

# CORS 設定
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8501",  # Streamlit
        "http://127.0.0.1:8501",
        "http://localhost:8000",  # Django
        "http://127.0.0.1:8000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Pydantic 模型
class StockPredictionRequest(BaseModel):
    """股票預測請求"""
    stock_code: str
    model_type: str = "lstm"  # lstm, rf, xgb
    days: int = 1


class StockPredictionResponse(BaseModel):
    """股票預測回應"""
    stock_code: str
    model_type: str
    prediction: float
    confidence: Optional[float] = None
    message: str


class TechnicalIndicatorRequest(BaseModel):
    """技術指標計算請求"""
    stock_code: str
    prices: List[float]  # 歷史價格列表


class TechnicalIndicatorResponse(BaseModel):
    """技術指標回應"""
    stock_code: str
    ma5: Optional[float] = None
    ma20: Optional[float] = None
    rsi: Optional[float] = None
    macd: Optional[float] = None


@app.get("/")
async def root():
    """根路徑"""
    return {
        "service": "AI Stock Insight API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """健康檢查"""
    return {
        "status": "ok",
        "service": "FastAPI AI Service",
        "version": "1.0.0"
    }


@app.post("/api/v1/predict", response_model=StockPredictionResponse)
async def predict_stock(request: StockPredictionRequest):
    """
    股票價格預測
    
    - **stock_code**: 股票代碼（例如：2330）
    - **model_type**: 模型類型（lstm, rf, xgb）
    - **days**: 預測天數
    """
    try:
        # TODO: 實際應用中應該從資料庫或主專案取得歷史價格
        # 這裡使用模擬資料進行示範
        import random
        base_price = 500.0
        mock_prices = [base_price * (1 + random.uniform(-0.1, 0.1)) for _ in range(30)]
        
        # 使用工具函數進行預測
        prediction = predict_price_simple(mock_prices, request.model_type)
        confidence = calculate_confidence(mock_prices, prediction)
        
        return StockPredictionResponse(
            stock_code=request.stock_code,
            model_type=request.model_type,
            prediction=prediction,
            confidence=confidence,
            message=f"使用 {request.model_type.upper()} 模型預測 {request.stock_code} 未來 {request.days} 天價格為 ${prediction:.2f}"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/indicators", response_model=TechnicalIndicatorResponse)
async def calculate_indicators(request: TechnicalIndicatorRequest):
    """
    計算技術指標
    
    - **stock_code**: 股票代碼
    - **prices**: 歷史價格列表
    """
    try:
        if len(request.prices) < 20:
            raise HTTPException(
                status_code=400,
                detail="需要至少 20 筆價格資料才能計算技術指標"
            )
        
        # 使用工具函數計算技術指標
        prices = request.prices
        ma5 = calculate_ma(prices, 5)
        ma20 = calculate_ma(prices, 20)
        rsi = calculate_rsi(prices, 14)
        macd = calculate_macd(prices, 12, 26, 9)
        
        return TechnicalIndicatorResponse(
            stock_code=request.stock_code,
            ma5=round(ma5, 2) if ma5 else None,
            ma20=round(ma20, 2) if ma20 else None,
            rsi=rsi,
            macd=macd
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/v1/models")
async def list_models():
    """列出可用的模型"""
    return {
        "models": [
            {
                "type": "lstm",
                "name": "LSTM 深度學習模型",
                "description": "使用 LSTM 進行股價預測",
                "status": "available"
            },
            {
                "type": "rf",
                "name": "Random Forest 模型",
                "description": "使用 Random Forest 進行漲跌預測",
                "status": "available"
            },
            {
                "type": "xgb",
                "name": "XGBoost 模型",
                "description": "使用 XGBoost 進行漲跌預測",
                "status": "available"
            }
        ]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)

