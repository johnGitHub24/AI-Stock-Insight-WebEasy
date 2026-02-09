# AI Stock Insight WebEasy

> 🎯 **專注於 Web 層的 AI 股票分析平台** - Django + Streamlit + FastAPI 完整 Web 解決方案

---

## 📋 專案定位

**AI Stock Insight WebEasy** 是 **AI Stock Insight** 專案的 **Web 層獨立版本**，專注於：

- 🌐 **Web 應用開發**（Django 後端 + Streamlit 前端）
- 🤖 **AI 服務 API**（FastAPI 模型推論服務）
- 📊 **Dashboard 視覺化**（互動式金融儀表板）
- 🔐 **使用者管理系統**（登入、認證、後台管理）

**未來規劃：** 與主專案 **AI Stock Insight**（資料爬蟲、NLP、ML/DL 訓練）整合，形成完整的 AI 金融平台。

---

## 🏗️ 系統架構圖（V1.0）

```mermaid
graph TB
    subgraph Frontend["🎨 Frontend Layer"]
        STREAMLIT["Streamlit UI<br/>📊 Dashboard<br/>📈 圖表 / 報告頁面"]
    end
    
    subgraph Backend["⚙️ Backend Application Layer"]
        DJANGO["Django Framework<br/>🔐 使用者管理 / Login / Auth<br/>👨‍💼 後台管理 Admin<br/>📋 任務狀態查詢 / 記錄<br/>🗄️ ORM + Database Models<br/>🌐 Web Page 公司面試展示用"]
    end
    
    subgraph AIService["🤖 AI Service Layer"]
        FASTAPI["FastAPI<br/>🧠 模型推論 API<br/>💡 LLM Insight Engine<br/>📊 技術指標 API"]
    end
    
    subgraph DataLayer["💾 Data Layer"]
        DATABASE["Postgres / MySQL / SQLite<br/>📈 股票資料<br/>📰 新聞資料<br/>📊 技術指標<br/>🤖 模型結果 / 記錄"]
    end
    
    STREAMLIT -->|REST API| DJANGO
    DJANGO -->|Internal API Call HTTP| FASTAPI
    DJANGO -->|ORM| DATABASE
    FASTAPI -->|Read| DATABASE
```

> 📖 **詳細架構說明**：[系統架構文件](docs/architecture/system_architecture_v1.md)

---

## ⭐ 專案亮點

### 🎯 專注於 Web 層開發

- ✅ **Django 後端**：完整的 Web 應用框架
  - 使用者認證與授權
  - Django Admin 後台管理
  - REST API（Django REST Framework）
  - ORM 資料庫操作

- ✅ **Streamlit 前端**：快速開發 Dashboard
  - 互動式圖表展示
  - 資料視覺化
  - 報告生成頁面

- ✅ **FastAPI AI 服務**：獨立的 AI 推論服務
  - 模型推論 API
  - LLM Insight Engine
  - 技術指標計算

### 🔗 與主專案的關係

```
AI Stock Insight（主專案）
├── 資料爬蟲（Crawler）
├── NLP 處理（Text Processing）
├── ML/DL 訓練（Model Training）
└── 資料處理（Data Processing）

AI Stock Insight WebEasy（本專案）
├── Django 後端（Web Application）
├── Streamlit 前端（Dashboard）
├── FastAPI AI 服務（Model Inference）
└── 資料庫層（Database）

未來整合：
主專案（訓練模型） → WebEasy（部署模型 + Web 展示）
```

---

## 🚀 快速開始

### ⭐ 一鍵快速啟動（推薦）

**Windows 用戶：**
```bash
# 雙擊執行或命令列執行
scripts\start\快速啟動.bat
```

**Linux/Mac 用戶：**
```bash
# 賦予執行權限（首次）
chmod +x scripts/start/快速啟動.sh

# 執行
./scripts/start/快速啟動.sh
```

這個腳本會自動完成：
1. ✅ 安裝所有依賴套件
2. ✅ 初始化資料庫
3. ✅ 產生測試資料（可選）
4. ✅ 啟動服務（可選）

---

### 分步驟啟動

#### 1. 安裝依賴

**Windows:**
```bash
scripts\setup\安裝依賴.bat
```

**Linux/Mac:**
```bash
cd backend && pip install -r requirements.txt
cd ../api && pip install -r requirements.txt
cd ../frontend && pip install -r requirements.txt
```

#### 2. 初始化資料庫

**Windows:**
```bash
scripts\setup\初始化資料庫.bat
```

**Linux/Mac:**
```bash
cd backend
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser  # 可選
```

#### 3. 產生測試資料（可選）

**Windows:**
```bash
scripts\setup\產生測試資料.bat          # 預設：2330, 100天
scripts\setup\產生測試資料.bat 2330 100  # 自訂參數
```

**Linux/Mac:**
```bash
cd backend
python manage.py create_test_data --stock-code 2330 --days 100
```

#### 4. 啟動服務

**Windows - 啟動所有服務:**
```bash
scripts\start\啟動所有服務.bat
```

**Windows - 分別啟動:**
```bash
scripts\start\啟動_Django.bat
scripts\start\啟動_FastAPI.bat
scripts\start\啟動_Streamlit.bat
```

**Linux/Mac:**
```bash
# Django 後端
cd backend && python manage.py runserver &

# FastAPI 服務
cd api && python main.py &

# Streamlit Dashboard
cd frontend && streamlit run app.py &
```

---

### 📋 可用腳本

| 腳本名稱 | 功能 | 位置 |
|---------|------|------|
| `快速啟動.bat` / `快速啟動.sh` | 一鍵完成所有步驟 | `scripts/start/` |
| `安裝依賴.bat` | 安裝所有依賴套件 | `scripts/setup/` |
| `初始化資料庫.bat` | 執行資料庫遷移 | `scripts/setup/` |
| `產生測試資料.bat` | 產生測試資料 | `scripts/setup/` |
| `啟動所有服務.bat` | 啟動所有服務 | `scripts/start/` |

> 📖 **詳細啟動說明**：[啟動指南](docs/guides/啟動指南.md) | [快速啟動指南](docs/guides/README_快速啟動.md)

---

## 📁 專案結構

```
AI Stock Insight WebEasy/
├── backend/              # Django 後端
│   ├── manage.py
│   ├── config/
│   ├── apps/
│   └── requirements.txt
│
├── frontend/             # Streamlit 前端
│   ├── app.py
│   └── requirements.txt
│
├── api/                  # FastAPI AI 服務
│   ├── main.py
│   └── requirements.txt
│
├── docs/                 # 文件
│   ├── architecture/     # 架構文件
│   ├── diagrams/         # Mermaid 圖表
│   ├── guides/           # 使用指南
│   ├── reports/          # 專案報告
│   ├── html/             # HTML 頁面
│   └── index.html        # 文件索引
│
├── scripts/               # 腳本
│   ├── setup/            # 安裝/初始化腳本
│   └── start/            # 啟動腳本
│
├── src/                  # 共用模組
│   └── utils/
│
└── README.md
```

---

## 🔗 與主專案整合規劃

### 階段 1：獨立開發（當前）
- ✅ WebEasy 專案獨立開發
- ✅ Django + Streamlit + FastAPI 基礎架構
- ✅ 資料庫設計與 API 開發

### 階段 2：API 整合
- [ ] 定義主專案與 WebEasy 的 API 介面
- [ ] 主專案提供模型訓練 API
- [ ] WebEasy 呼叫主專案 API 取得模型

### 階段 3：資料整合
- [ ] 共用資料庫設計
- [ ] 資料同步機制
- [ ] 統一資料格式

### 階段 4：完整整合
- [ ] 單一部署流程
- [ ] 統一配置管理
- [ ] 完整系統測試

> 📖 **詳細整合說明**：[整合規劃文件](docs/architecture/integration_plan.md)

---

## 📚 相關文件

### 📊 互動式文件（推薦）⭐

- **[文件索引](docs/index.html)** - 互動式文件入口，一目了然所有文件
- **[系統架構圖](docs/html/system_architecture.html)** - 互動式系統架構圖，包含 Mermaid 圖表

> 💡 **提示**：執行 `docs\start_server.bat` 啟動文件伺服器，然後訪問 `http://localhost:8080/index.html` 查看完整的互動式文件！

### 📖 文件分類

- **架構文件**：[系統架構文件](docs/architecture/system_architecture_v1.md) | [整合規劃](docs/architecture/integration_plan.md)
- **使用指南**：[啟動指南](docs/guides/啟動指南.md) | [快速啟動指南](docs/guides/README_快速啟動.md)
- **專案報告**：[完整實作報告](docs/reports/完整實作報告.md) | [專案狀態](docs/reports/PROJECT_STATUS.md)
- **主專案**：[主專案 README](../AI%20Stock%20Insight/README.md)

---

## 🎓 技術棧

### 後端
- **Django 4.x** - Web 應用框架
- **Django REST Framework** - REST API
- **PostgreSQL** - 資料庫

### 前端
- **Streamlit** - Dashboard 框架
- **Plotly** - 互動式圖表

### AI 服務
- **FastAPI** - 高效能 API 框架
- **TensorFlow / PyTorch** - 模型推論

---

## 📝 開發狀態

- [x] 專案架構設計
- [x] 目錄結構建立
- [x] Django 後端開發（基礎架構完成）
- [x] FastAPI AI 服務開發（基礎架構完成）
- [x] Streamlit Dashboard 開發（基礎頁面完成）
- [x] 資料庫模型設計
- [x] API 端點建立
- [ ] 資料庫遷移與測試
- [ ] 模型推論邏輯實作
- [ ] 完整功能測試

---

## 🤝 與主專案的協作

**主專案負責：**
- 資料爬蟲與處理
- NLP 文字分析
- ML/DL 模型訓練
- 特徵工程

**WebEasy 專案負責：**
- Web 應用開發
- 使用者介面
- 模型部署與推論
- 資料視覺化

**整合方式：**
- API 呼叫（主專案提供訓練 API）
- 資料庫共用（統一資料格式）
- 模型檔案共享（模型版本管理）

---

**最後更新**：2025-12-10

