# AI Stock Insight WebEasy 整合規劃

## 📋 整合目標

將 **AI Stock Insight WebEasy**（Web 層專案）與 **AI Stock Insight**（主專案）整合，形成完整的 AI 金融平台。

---

## 🔗 專案關係

### 主專案：AI Stock Insight

**職責：**
- 📥 資料爬蟲（股票、新聞）
- 🔤 NLP 處理（斷詞、情緒分析）
- 🎓 模型訓練（ML/DL 模型）
- 🔧 特徵工程
- 📊 資料處理與清洗

**產出：**
- 訓練好的模型檔案（.pkl, .h5）
- 處理過的資料（CSV, Database）
- 技術指標計算結果

---

### WebEasy 專案：AI Stock Insight WebEasy

**職責：**
- 🌐 Web 應用開發（Django）
- 📊 Dashboard 展示（Streamlit）
- 🤖 模型推論服務（FastAPI）
- 🔐 使用者管理系統
- 📈 資料視覺化

**需求：**
- 模型檔案（用於推論）
- 資料（用於展示）
- API 介面（用於整合）

---

## 🔄 整合方式

### 方式 1：API 整合（推薦）

**架構：**

```
主專案（AI Stock Insight）
├── 提供 REST API
│   ├── /api/v1/models/train        # 模型訓練
│   ├── /api/v1/data/stock          # 股票資料
│   ├── /api/v1/data/news           # 新聞資料
│   └── /api/v1/models/download     # 下載模型
│
WebEasy 專案（本專案）
├── 呼叫主專案 API
│   ├── 取得模型檔案
│   ├── 取得資料
│   └── 觸發訓練任務
```

**優點：**
- ✅ 專案完全獨立
- ✅ 可分別部署
- ✅ 易於維護

**缺點：**
- ❌ 需要網路連線
- ❌ API 版本管理

---

### 方式 2：資料庫共用

**架構：**

```
主專案（AI Stock Insight）
├── 寫入資料庫
│   ├── stock_prices
│   ├── news
│   ├── technical_indicators
│   └── model_results
│
WebEasy 專案（本專案）
├── 讀取資料庫
│   ├── 顯示資料
│   ├── 模型推論
│   └── 生成報告
```

**優點：**
- ✅ 資料即時同步
- ✅ 不需要 API 呼叫
- ✅ 效能較好

**缺點：**
- ❌ 需要共用資料庫
- ❌ 資料庫設計需要協調

---

### 方式 3：模型檔案共享

**架構：**

```
主專案（AI Stock Insight）
├── 訓練模型
│   ├── models/rf_model.pkl
│   ├── models/xgb_model.pkl
│   └── models/lstm_model.h5
│
WebEasy 專案（本專案）
├── 讀取模型檔案
│   ├── 載入模型
│   ├── 提供推論服務
│   └── 更新模型版本
```

**優點：**
- ✅ 模型版本管理
- ✅ 離線可用
- ✅ 效能最佳

**缺點：**
- ❌ 需要檔案同步機制
- ❌ 模型更新需要重啟服務

---

## 📅 整合階段規劃

### 階段 1：獨立開發（當前）✅

**目標：** 兩個專案獨立開發，建立基礎架構

**主專案：**
- [x] 資料爬蟲模組
- [x] NLP 處理模組
- [x] 模型訓練模組
- [ ] API 介面設計

**WebEasy 專案：**
- [x] 專案架構設計
- [ ] Django 後端開發
- [ ] FastAPI AI 服務開發
- [ ] Streamlit Dashboard 開發

---

### 階段 2：API 介面定義（預計 1-2 週）

**目標：** 定義兩個專案之間的 API 介面

**任務：**
- [ ] 設計主專案 API 規格
- [ ] 實作模型訓練 API
- [ ] 實作資料取得 API
- [ ] 實作模型下載 API
- [ ] API 文檔撰寫

**API 範例：**

```python
# 主專案提供
POST /api/v1/models/train
{
    "stock_code": "2330",
    "model_type": "lstm",
    "parameters": {...}
}

GET /api/v1/models/{model_id}/download
# 返回模型檔案

GET /api/v1/data/stock/{stock_code}
# 返回股票資料
```

---

### 階段 3：資料格式統一（預計 1 週）

**目標：** 統一兩個專案的資料格式

**任務：**
- [ ] 定義資料格式規範（JSON Schema）
- [ ] 統一股票資料格式
- [ ] 統一新聞資料格式
- [ ] 統一模型輸出格式
- [ ] 資料驗證機制

**資料格式範例：**

```json
{
    "stock_code": "2330",
    "date": "2025-12-10",
    "price": {
        "open": 500.0,
        "high": 510.0,
        "low": 495.0,
        "close": 505.0
    },
    "technical_indicators": {
        "ma5": 500.5,
        "ma20": 498.0,
        "rsi": 65.0,
        "macd": 2.5
    }
}
```

---

### 階段 4：整合測試（預計 1-2 週）

**目標：** 測試兩個專案的整合

**任務：**
- [ ] 端對端測試（E2E Testing）
- [ ] API 整合測試
- [ ] 資料同步測試
- [ ] 模型推論測試
- [ ] 效能測試

---

### 階段 5：部署整合（預計 1-2 週）

**目標：** 整合部署兩個專案

**任務：**
- [ ] Docker 容器化
- [ ] Docker Compose 配置
- [ ] 環境變數管理
- [ ] 監控與日誌
- [ ] CI/CD 流程

**部署架構：**

```yaml
# docker-compose.yml
services:
  main-project:
    # 主專案服務
    ports:
      - "8000:8000"
  
  webeasy-django:
    # Django 後端
    ports:
      - "8001:8001"
  
  webeasy-fastapi:
    # FastAPI AI 服務
    ports:
      - "8002:8002"
  
  webeasy-streamlit:
    # Streamlit 前端
    ports:
      - "8501:8501"
  
  postgres:
    # 共用資料庫
    ports:
      - "5432:5432"
```

---

## 🔧 技術實作細節

### 1. 模型檔案管理

**方案：** 使用模型版本管理系統

```python
# 主專案：訓練後上傳模型
POST /api/v1/models/upload
{
    "model_type": "lstm",
    "version": "v1.0.0",
    "file": <model_file>
}

# WebEasy：定期檢查並下載新模型
GET /api/v1/models/latest?type=lstm
# 下載最新模型並更新服務
```

---

### 2. 資料同步機制

**方案：** 使用訊息佇列（Message Queue）

```python
# 主專案：資料更新時發送訊息
publish_message({
    "event": "stock_data_updated",
    "stock_code": "2330",
    "timestamp": "2025-12-10T10:00:00Z"
})

# WebEasy：訂閱訊息並更新資料
subscribe_message("stock_data_updated", update_stock_data)
```

---

### 3. API 認證

**方案：** 使用 JWT Token

```python
# 主專案：提供認證 API
POST /api/v1/auth/login
{
    "username": "webeasy",
    "password": "***"
}
# 返回 JWT Token

# WebEasy：使用 Token 呼叫 API
headers = {
    "Authorization": "Bearer <jwt_token>"
}
response = requests.get(url, headers=headers)
```

---

## 📊 整合檢查清單

### 主專案準備
- [ ] API 介面實作完成
- [ ] API 文檔撰寫完成
- [ ] 模型版本管理機制
- [ ] 資料格式規範文件
- [ ] 測試環境建立

### WebEasy 專案準備
- [ ] Django 後端開發完成
- [ ] FastAPI AI 服務完成
- [ ] Streamlit Dashboard 完成
- [ ] API 客戶端實作
- [ ] 錯誤處理機制

### 整合測試
- [ ] API 連線測試
- [ ] 資料格式驗證
- [ ] 模型推論測試
- [ ] 端對端流程測試
- [ ] 效能測試

---

## 🎯 成功標準

### 功能完整性
- ✅ WebEasy 可以呼叫主專案 API
- ✅ WebEasy 可以取得並使用模型
- ✅ WebEasy 可以顯示主專案處理的資料
- ✅ 兩個專案可以獨立部署

### 效能標準
- ✅ API 回應時間 < 1 秒
- ✅ 模型推論時間 < 3 秒
- ✅ 資料同步延遲 < 5 分鐘

### 穩定性標準
- ✅ 系統可用性 > 99%
- ✅ 錯誤處理完善
- ✅ 日誌記錄完整

---

## 📚 相關文件

- [WebEasy 系統架構](system_architecture_v1.md)
- [主專案架構](../AI%20Stock%20Insight/docs/architecture/system_architecture_v1.md)
- [API 規格文件](../api_specification.md)（待建立）

---

**最後更新**：2025-12-10

