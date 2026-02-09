@echo off
chcp 65001 >nul
echo ========================================
echo 啟動所有服務
echo ========================================
echo.

cd /d %~dp0

echo 將啟動以下服務：
echo - Django 後端 (http://localhost:8000)
echo - FastAPI 服務 (http://localhost:8001)
echo - Streamlit Dashboard (http://localhost:8501)
echo.
pause

echo 啟動 Django 後端...
start "Django Backend" cmd /k "cd /d %~dp0..\..\backend && python manage.py runserver"

timeout /t 3 /nobreak >nul

echo 啟動 FastAPI 服務...
start "FastAPI Service" cmd /k "cd /d %~dp0..\..\api && python main.py"

timeout /t 3 /nobreak >nul

echo 啟動 Streamlit Dashboard...
start "Streamlit Dashboard" cmd /k "cd /d %~dp0..\..\frontend && streamlit run app.py"

echo.
echo ✅ 所有服務已啟動！
echo.
echo 服務網址：
echo - Django 後端: http://localhost:8000
echo - Django Admin: http://localhost:8000/admin
echo - FastAPI 服務: http://localhost:8001
echo - FastAPI 文檔: http://localhost:8001/docs
echo - Streamlit Dashboard: http://localhost:8501
echo.
echo 按任意鍵關閉此視窗（服務將繼續運行）
pause >nul

