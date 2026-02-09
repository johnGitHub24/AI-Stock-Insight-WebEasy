# 📁 目錄結構整理說明

## ✅ 整理完成

專案目錄結構已重新整理，所有文件分類到對應目錄，方便維護和管理。

---

## 📂 新的目錄結構

```
AI Stock Insight WebEasy/
│
├── 📁 backend/                    # Django 後端
├── 📁 api/                        # FastAPI AI 服務
├── 📁 frontend/                   # Streamlit Dashboard
│
├── 📁 docs/                       # 📚 所有文件
│   ├── architecture/              # 架構文件
│   ├── diagrams/                  # Mermaid 圖表
│   ├── guides/                    # 使用指南
│   ├── reports/                   # 專案報告
│   ├── html/                      # HTML 頁面
│   ├── index.html                 # 文件索引（入口）⭐
│   └── start_server.bat           # 啟動文件伺服器
│
├── 📁 scripts/                    # 🔧 所有腳本
│   ├── setup/                     # 安裝/初始化腳本
│   └── start/                     # 啟動腳本
│
├── 📁 src/                        # 共用模組
├── README.md                      # 專案主 README
└── 目錄結構說明.md                # 本文件
```

---

## 🎯 主要變更

### 文件移動

| 原位置 | 新位置 |
|--------|--------|
| `啟動指南.md` | `docs/guides/啟動指南.md` |
| `README_快速啟動.md` | `docs/guides/README_快速啟動.md` |
| `完整實作報告.md` | `docs/reports/完整實作報告.md` |
| `實作完成報告.md` | `docs/reports/實作完成報告.md` |
| `PROJECT_STATUS.md` | `docs/reports/PROJECT_STATUS.md` |

### 腳本移動

| 原位置 | 新位置 |
|--------|--------|
| `安裝依賴.bat` | `scripts/setup/安裝依賴.bat` |
| `初始化資料庫.bat` | `scripts/setup/初始化資料庫.bat` |
| `產生測試資料.bat` | `scripts/setup/產生測試資料.bat` |
| `快速啟動.bat` | `scripts/start/快速啟動.bat` |
| `快速啟動.sh` | `scripts/start/快速啟動.sh` |
| `啟動所有服務.bat` | `scripts/start/啟動所有服務.bat` |
| `backend\啟動_Django.bat` | `scripts/start/啟動_Django.bat` |
| `api\啟動_FastAPI.bat` | `scripts/start/啟動_FastAPI.bat` |
| `frontend\啟動_Streamlit.bat` | `scripts/start/啟動_Streamlit.bat` |

---

## 🚀 快速使用

### 查看系統架構（推薦）⭐

```bash
# 啟動文件伺服器
cd docs
start_server.bat

# 然後訪問
http://localhost:8080/index.html
```

### 快速啟動專案

```bash
# Windows
scripts\start\快速啟動.bat

# Linux/Mac
./scripts/start/快速啟動.sh
```

### 安裝依賴

```bash
# Windows
scripts\setup\安裝依賴.bat
```

---

## 📊 互動式文件

### 文件索引頁面

**位置：** `docs/index.html`

**功能：**
- 美觀的文件分類索引
- 快速連結到所有重要文件
- 專案目錄結構展示

**啟動方式：**
```bash
cd docs
start_server.bat
# 訪問 http://localhost:8080/index.html
```

### 系統架構圖頁面

**位置：** `docs/html/system_architecture.html`

**功能：**
- 互動式 Mermaid 系統架構圖
- 架構層級詳細說明
- 技術棧介紹
- API 端點列表
- 工作流程圖

**特色：**
- 一目了然的系統架構
- 適合面試展示
- 包含完整的技術說明

---

## 📋 文件分類

### 📁 docs/architecture/ - 架構文件
- `system_architecture_v1.md` - 系統架構說明
- `integration_plan.md` - 整合規劃

### 📁 docs/diagrams/ - Mermaid 圖表
- `system_architecture.mmd` - 系統架構圖
- `workflow.mmd` - 工作流程圖
- `module_structure.mmd` - 模組結構圖

### 📁 docs/guides/ - 使用指南
- `啟動指南.md` - 完整啟動說明
- `README_快速啟動.md` - 快速啟動指南

### 📁 docs/reports/ - 專案報告
- `完整實作報告.md` - 完整實作報告
- `實作完成報告.md` - 實作完成報告
- `PROJECT_STATUS.md` - 專案狀態

### 📁 docs/html/ - HTML 頁面
- `system_architecture.html` - 互動式系統架構圖

---

## 🔧 腳本分類

### 📁 scripts/setup/ - 安裝/初始化
- `安裝依賴.bat` - 安裝所有依賴套件
- `初始化資料庫.bat` - 執行資料庫遷移
- `產生測試資料.bat` - 產生測試資料

### 📁 scripts/start/ - 啟動腳本
- `快速啟動.bat` / `快速啟動.sh` - 一鍵完成所有步驟
- `啟動所有服務.bat` - 啟動所有服務
- `啟動_Django.bat` - 啟動 Django
- `啟動_FastAPI.bat` - 啟動 FastAPI
- `啟動_Streamlit.bat` - 啟動 Streamlit

---

## ✅ 整理優勢

1. **清晰的目錄結構**
   - 文件集中在 `docs/` 目錄
   - 腳本集中在 `scripts/` 目錄
   - 根目錄更乾淨

2. **更好的維護性**
   - 文件分類清楚
   - 腳本分類清楚
   - 容易找到需要的文件

3. **互動式文件**
   - 美觀的文件索引頁面
   - 互動式系統架構圖
   - 包含 Mermaid 圖表

---

## 📚 相關文件

- [專案 README](README.md)
- [目錄結構說明](目錄結構說明.md)
- [整理完成報告](整理完成報告.md)
- [文件索引](docs/index.html) ⭐
- [系統架構圖](docs/html/system_architecture.html) ⭐

---

**整理完成時間**：2025-12-10

