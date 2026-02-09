# 🚀 快速啟動指南

## 一鍵啟動（最簡單）⭐

### Windows 用戶

**雙擊執行：**
```
快速啟動.bat
```

這個腳本會自動：
1. ✅ 安裝所有依賴套件
2. ✅ 初始化資料庫
3. ✅ 產生測試資料（可選）
4. ✅ 啟動所有服務

---

### Linux/Mac 用戶

```bash
# 賦予執行權限（首次）
chmod +x 快速啟動.sh

# 執行
./快速啟動.sh
```

---

## 分步驟啟動

### 步驟 1：安裝依賴

**Windows:**
```bash
安裝依賴.bat
```

**Linux/Mac:**
```bash
cd backend && pip install -r requirements.txt
cd ../api && pip install -r requirements.txt
cd ../frontend && pip install -r requirements.txt
```

---

### 步驟 2：初始化資料庫

**Windows:**
```bash
初始化資料庫.bat
```

**Linux/Mac:**
```bash
cd backend
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser  # 可選
```

---

### 步驟 3：產生測試資料（可選）

**Windows:**
```bash
產生測試資料.bat          # 預設：2330, 100天
產生測試資料.bat 2330 100  # 自訂參數
```

**Linux/Mac:**
```bash
cd backend
python manage.py create_test_data --stock-code 2330 --days 100
```

---

### 步驟 4：啟動服務

**Windows - 啟動所有服務:**
```bash
啟動所有服務.bat
```

**Windows - 分別啟動:**
```bash
# Django 後端
backend\啟動_Django.bat

# FastAPI 服務
api\啟動_FastAPI.bat

# Streamlit Dashboard
frontend\啟動_Streamlit.bat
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

## 📋 可用腳本列表

| 腳本名稱 | 功能 | 平台 |
|---------|------|------|
| `快速啟動.bat` / `快速啟動.sh` | 一鍵完成所有步驟 | Windows / Linux/Mac |
| `安裝依賴.bat` | 安裝所有依賴套件 | Windows |
| `初始化資料庫.bat` | 執行資料庫遷移 | Windows |
| `產生測試資料.bat` | 產生測試資料 | Windows |
| `啟動所有服務.bat` | 啟動所有服務 | Windows |
| `backend\啟動_Django.bat` | 啟動 Django | Windows |
| `api\啟動_FastAPI.bat` | 啟動 FastAPI | Windows |
| `frontend\啟動_Streamlit.bat` | 啟動 Streamlit | Windows |

---

## 🌐 服務網址

啟動成功後，可以訪問：

- **Django 後端**: http://localhost:8000
- **Django Admin**: http://localhost:8000/admin
- **FastAPI 服務**: http://localhost:8001
- **FastAPI 文檔**: http://localhost:8001/docs
- **Streamlit Dashboard**: http://localhost:8501

---

## ⚠️ 注意事項

1. **首次執行**：建議使用 `快速啟動.bat` 完成所有初始化
2. **依賴安裝**：如果安裝失敗，請檢查 Python 和 pip 是否正確安裝
3. **端口占用**：確保 8000、8001、8501 端口未被占用
4. **資料庫**：首次執行會自動建立 SQLite 資料庫

---

## 🆘 常見問題

### Q: 依賴安裝失敗？
**A:** 檢查 Python 版本（需要 3.9+）和網路連線

### Q: 資料庫遷移失敗？
**A:** 刪除 `backend/db.sqlite3` 後重新執行遷移

### Q: 服務無法啟動？
**A:** 檢查端口是否被占用，或查看錯誤訊息

### Q: 測試資料產生失敗？
**A:** 可能資料已存在，可以刪除後重新產生

---

**最後更新**：2025-12-10

