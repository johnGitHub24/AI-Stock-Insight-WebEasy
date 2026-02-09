# AI Stock Insight WebEasy 系統架構圖（V1.0）

## 📐 專案定位

**AI Stock Insight WebEasy** 專注於 **Web 層開發**，提供完整的 Web 應用解決方案，未來將與主專案 **AI Stock Insight** 整合。

---

## 🏗️ 系統架構總覽

```mermaid
graph TB
    subgraph Frontend["Frontend Layer"]
        STREAMLIT[Streamlit UI<br/>Dashboard 圖表報告頁面]
    end
    
    subgraph Backend["Backend Application Layer"]
        DJANGO[Django Framework<br/>使用者管理 Login Auth<br/>後台管理 Admin ORM Database Models<br/>REST API Web Page]
    end
    
    subgraph AIService["AI Service Layer"]
        FASTAPI[FastAPI<br/>模型推論 API<br/>LLM Insight Engine<br/>技術指標 API]
    end
    
    subgraph DataLayer["Data Layer"]
        DATABASE[Postgres MySQL SQLite<br/>股票資料 新聞資料<br/>技術指標 模型結果記錄]
    end
    
    STREAMLIT -->|REST API| DJANGO
    DJANGO -->|Internal API Call| FASTAPI
    DJANGO -->|ORM| DATABASE
    FASTAPI -->|Read| DATABASE
```

---

## 🧩 架構層級說明

### 1. Frontend Layer（前端層）- Streamlit UI

**技術棧：** Streamlit

**功能：**
- 📊 **Dashboard**：互動式金融儀表板
- 📈 **圖表展示**：股價走勢、技術指標、情緒分析
- 📄 **報告頁面**：每日分析報告、模型預測結果

**優勢：**
- 快速開發，適合原型展示
- 內建圖表元件，美化容易
- 面試官可直接看到視覺化成果

---

### 2. Backend Application Layer（後端應用層）- Django

**技術棧：** Django + Django REST Framework

**功能：**
- 🔐 **使用者管理**：Login / Authentication / Authorization
- 👨‍💼 **後台管理**：Django Admin 管理介面
- 📋 **任務狀態查詢**：記錄所有分析任務的執行狀態
- 🗄️ **ORM + Database Models**：資料模型定義與資料庫操作
- 🌐 **Web Page**：公司面試展示用的網頁介面
- 🔌 **REST API**：提供 API 給前端和其他服務呼叫

**為什麼選擇 Django？**
- ✅ **完整產品感**：面試官會覺得這是「完整的 Web 系統」
- ✅ **後台管理**：Django Admin 開箱即用，展示專業度
- ✅ **使用者系統**：展示你會做 Login、Auth、Session 管理
- ✅ **ORM 優勢**：資料庫操作簡潔，易於維護

---

### 3. AI Service Layer（AI 服務層）- FastAPI

**技術棧：** FastAPI

**功能：**
- 🧠 **模型推論 API**：提供 ML/LSTM 模型預測服務
- 💡 **LLM Insight Engine**：整合 LLM 生成投資洞察
- 📊 **技術指標 API**：計算並提供技術指標資料

**為什麼選擇 FastAPI？**
- ✅ **輕量快速**：適合 AI 推論服務
- ✅ **業界標準**：ML/DL 模型部署的常見選擇
- ✅ **自動文檔**：Swagger UI 自動生成 API 文檔
- ✅ **非同步支援**：高效處理多個請求
- ✅ **與 Django 分離**：AI 服務獨立，不影響主系統

---

### 4. Data Layer（資料層）

**技術棧：** PostgreSQL / MySQL / SQLite

**資料表設計：**
- 📈 **股票資料表**：歷史股價、技術指標
- 📰 **新聞資料表**：新聞標題、內容、日期、URL
- 📊 **技術指標表**：MA、RSI、MACD 等指標
- 🤖 **模型結果表**：預測結果、模型版本、準確率
- 📋 **任務記錄表**：任務執行記錄、狀態
- 👤 **使用者表**：使用者帳號、權限

**資料庫選擇建議：**
- **開發階段**：SQLite（簡單快速）
- **生產環境**：PostgreSQL（功能完整）或 MySQL（穩定可靠）

---

## 🔄 資料流向

1. **使用者請求** → Streamlit UI
2. **前端請求** → Django REST API
3. **Django 處理** → 呼叫 FastAPI（模型推論）
4. **FastAPI 回應** → 返回預測結果
5. **Django 儲存** → 寫入資料庫
6. **資料庫更新** → Django ORM 讀取 → 返回前端

---

## 🔗 與主專案的整合規劃

### 當前階段：獨立開發

**WebEasy 專案獨立運作：**
- 使用模擬資料或測試資料
- 開發 Web 層功能
- 建立 API 介面規範

### 未來整合：API 整合

**整合方式：**

```
主專案（AI Stock Insight）
├── 提供模型訓練 API
├── 提供資料處理 API
└── 提供模型檔案

WebEasy 專案（本專案）
├── 呼叫主專案 API 取得模型
├── 使用主專案處理的資料
└── 部署模型提供推論服務
```

### 整合架構圖

```mermaid
graph LR
    subgraph Main["主專案：AI Stock Insight"]
        CRAWLER[資料爬蟲]
        NLP[NLP 處理]
        TRAIN[模型訓練]
    end
    
    subgraph WebEasy["WebEasy 專案"]
        DJANGO[Django 後端]
        FASTAPI[FastAPI AI 服務]
        STREAMLIT[Streamlit 前端]
    end
    
    TRAIN -->|模型檔案| FASTAPI
    CRAWLER -->|資料 API| DJANGO
    NLP -->|處理結果| DJANGO
```

---

## 🚀 部署建議

### 開發環境
- Streamlit：`localhost:8501`
- Django：`localhost:8000`
- FastAPI：`localhost:8001`
- SQLite：本地檔案

### 生產環境
- Streamlit：Docker 容器
- Django：Gunicorn + Nginx
- FastAPI：Uvicorn + Nginx
- PostgreSQL：雲端資料庫（AWS RDS / GCP Cloud SQL）

---

## 📚 相關文件

- [整合規劃文件](integration_plan.md)
- [專案 README](../../README.md)
- [主專案架構](../AI%20Stock%20Insight/docs/architecture/system_architecture_v1.md)

---

**最後更新**：2025-12-10

