"""
Streamlit Dashboard 主程式
"""
import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, timedelta

# 頁面設定
st.set_page_config(
    page_title="AI Stock Insight Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# API 設定
DJANGO_API_URL = "http://localhost:8000/api/v1"
FASTAPI_URL = "http://localhost:8001/api/v1"


def check_api_health():
    """檢查 API 服務狀態"""
    try:
        django_response = requests.get(f"{DJANGO_API_URL}/health/", timeout=5)
        fastapi_response = requests.get(f"{FASTAPI_URL.replace('/api/v1', '')}/health", timeout=5)
        return django_response.status_code == 200, fastapi_response.status_code == 200
    except:
        return False, False


def fetch_stocks():
    """取得股票列表"""
    try:
        response = requests.get(f"{DJANGO_API_URL}/stocks/stocks/", timeout=5)
        if response.status_code == 200:
            return response.json()['results'] if 'results' in response.json() else response.json()
        return []
    except:
        return []


def fetch_stock_prices(stock_code):
    """取得股票價格資料"""
    try:
        response = requests.get(
            f"{DJANGO_API_URL}/stocks/prices/?stock__code={stock_code}",
            timeout=5
        )
        if response.status_code == 200:
            data = response.json()['results'] if 'results' in response.json() else response.json()
            if data:
                df = pd.DataFrame(data)
                df['date'] = pd.to_datetime(df['date'])
                return df.sort_values('date')
        return pd.DataFrame()
    except:
        return pd.DataFrame()


def predict_stock(stock_code, model_type="lstm"):
    """取得股票預測"""
    try:
        response = requests.post(
            f"{FASTAPI_URL}/predict",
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
    except:
        return None


# 主標題
st.title("📈 AI Stock Insight Dashboard")
st.markdown("---")

# 側邊欄
with st.sidebar:
    st.header("⚙️ 設定")
    
    # API 狀態檢查
    django_ok, fastapi_ok = check_api_health()
    st.subheader("服務狀態")
    st.write(f"🟢 Django 後端: {'運行中' if django_ok else '❌ 離線'}")
    st.write(f"🟢 FastAPI 服務: {'運行中' if fastapi_ok else '❌ 離線'}")
    
    st.markdown("---")
    
    # 股票選擇
    stocks = fetch_stocks()
    if stocks:
        stock_options = {f"{s['code']} - {s['name']}": s['code'] for s in stocks}
        selected_stock_name = st.selectbox(
            "選擇股票",
            options=list(stock_options.keys())
        )
        selected_stock_code = stock_options[selected_stock_name]
    else:
        selected_stock_code = st.text_input("輸入股票代碼", value="2330")
        selected_stock_name = selected_stock_code
    
    # 模型選擇
    model_type = st.selectbox(
        "選擇預測模型",
        options=["lstm", "rf", "xgb"],
        format_func=lambda x: {
            "lstm": "LSTM 深度學習",
            "rf": "Random Forest",
            "xgb": "XGBoost"
        }[x]
    )
    
    st.markdown("---")
    st.info("💡 提示：確保 Django 和 FastAPI 服務正在運行")

# 主要內容區域
if selected_stock_code:
    st.header(f"📊 {selected_stock_code} - {selected_stock_name}")
    
    # 取得股票價格資料
    price_df = fetch_stock_prices(selected_stock_code)
    
    if not price_df.empty:
        # 價格走勢圖
        st.subheader("📈 股價走勢")
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=price_df['date'],
            y=price_df['close_price'],
            mode='lines',
            name='收盤價',
            line=dict(color='#1f77b4', width=2)
        ))
        fig.update_layout(
            title=f"{selected_stock_code} 股價走勢圖",
            xaxis_title="日期",
            yaxis_title="價格",
            height=400,
            hovermode='x unified'
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # 資料表格
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("📋 最新價格資料")
            latest_prices = price_df.head(10)[['date', 'open_price', 'high_price', 'low_price', 'close_price', 'volume']]
            st.dataframe(latest_prices, use_container_width=True)
        
        with col2:
            st.subheader("📊 統計資訊")
            if not price_df.empty:
                latest = price_df.iloc[0]
                st.metric("最新收盤價", f"${latest['close_price']:.2f}")
                st.metric("成交量", f"{latest['volume']:,}")
                st.metric("最高價", f"${price_df['high_price'].max():.2f}")
                st.metric("最低價", f"${price_df['low_price'].min():.2f}")
    else:
        st.warning(f"⚠️ 找不到 {selected_stock_code} 的價格資料")
    
    # AI 預測區塊
    st.markdown("---")
    st.subheader("🤖 AI 預測")
    
    if st.button("🔮 取得預測", type="primary"):
        with st.spinner("正在進行 AI 預測..."):
            prediction = predict_stock(selected_stock_code, model_type)
            
            if prediction:
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric(
                        "預測價格",
                        f"${prediction['prediction']:.2f}",
                        delta=f"信心度: {prediction.get('confidence', 0)*100:.1f}%"
                    )
                with col2:
                    st.metric("模型類型", prediction['model_type'].upper())
                with col3:
                    st.metric("股票代碼", prediction['stock_code'])
                
                st.success(f"✅ {prediction.get('message', '預測完成')}")
            else:
                st.error("❌ 預測失敗，請檢查 FastAPI 服務是否運行")
    else:
        st.info("👆 點擊上方按鈕取得 AI 預測結果")

# 頁尾
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: gray;'>
        <p>AI Stock Insight WebEasy Dashboard v1.0</p>
        <p>Powered by Django + FastAPI + Streamlit</p>
    </div>
    """,
    unsafe_allow_html=True
)





















