# 📚 AI Stock Insight WebEasy 文件目錄

## 📂 目錄結構

```
docs/
├── architecture/          # 架構文件
│   ├── system_architecture_v1.md    # 系統架構說明
│   └── integration_plan.md          # 整合規劃
│
├── diagrams/             # Mermaid 圖表
│   ├── system_architecture.mmd       # 系統架構圖
│   ├── workflow.mmd                 # 工作流程圖
│   └── module_structure.mmd         # 模組結構圖
│
├── guides/               # 使用指南
│   ├── 啟動指南.md                  # 完整啟動說明
│   └── README_快速啟動.md           # 快速啟動指南
│
├── reports/              # 專案報告
│   ├── 完整實作報告.md              # 完整實作報告
│   ├── 實作完成報告.md              # 實作完成報告
│   └── PROJECT_STATUS.md            # 專案狀態
│
├── html/                 # HTML 頁面
│   └── system_architecture.html     # 系統架構互動頁面
│
└── index.html            # 文件索引（入口頁面）
```

## 📖 文件分類

### 🏗️ 架構文件 (architecture/)

- **system_architecture_v1.md** - 完整的系統架構說明
- **integration_plan.md** - 與主專案的整合規劃

### 📊 圖表檔案 (diagrams/)

Mermaid 格式的圖表檔案，可在支援 Mermaid 的編輯器中查看：

- **system_architecture.mmd** - 系統架構圖
- **workflow.mmd** - 工作流程圖
- **module_structure.mmd** - 模組結構圖

### 📚 使用指南 (guides/)

- **啟動指南.md** - 完整的啟動說明
- **README_快速啟動.md** - 快速啟動指南

### 📊 專案報告 (reports/)

- **完整實作報告.md** - 完整實作報告
- **實作完成報告.md** - 實作完成報告
- **PROJECT_STATUS.md** - 專案狀態追蹤

### 🌐 HTML 頁面 (html/)

- **system_architecture.html** - 系統架構互動頁面（包含 Mermaid 圖表）

## 🚀 使用方式

### 1. 查看文件索引

打開 `index.html` 查看所有文件的分類索引。

**啟動方式：**
```bash
# 使用 Python HTTP 伺服器
cd docs
python -m http.server 8080

# 然後訪問
http://localhost:8080/index.html
```

### 2. 查看系統架構

直接打開 `html/system_architecture.html` 查看互動式系統架構圖。

### 3. 查看 Mermaid 圖表

Mermaid 圖表檔案（.mmd）可以在以下環境中查看：
- VS Code（安裝 Mermaid 擴展）
- GitHub（自動渲染）
- 線上 Mermaid 編輯器

## ⚠️ 注意事項

### CORS 限制

如果直接打開 HTML 檔案（file:// 協議），可能無法載入其他檔案。建議使用 HTTP 伺服器：

```bash
# 在 docs 目錄執行
python -m http.server 8080

# 然後訪問
http://localhost:8080/index.html
```

### 檔案路徑

- 從 `index.html` 訪問：使用相對路徑
- 從 `html/system_architecture.html` 訪問：路徑相對於 `html/` 目錄

## 📝 維護說明

### 新增文件

1. **架構文件** → 放入 `architecture/`
2. **使用指南** → 放入 `guides/`
3. **專案報告** → 放入 `reports/`
4. **圖表檔案** → 放入 `diagrams/`
5. **HTML 頁面** → 放入 `html/`

### 更新索引

新增文件後，記得更新 `index.html` 中的連結。

---

**最後更新**: 2025-12-10

