@echo off
chcp 65001 >nul
echo ========================================
echo AI Stock Insight WebEasy 快速啟動腳本
echo ========================================
echo.

cd /d %~dp0

:: 步驟 1: 安裝依賴
echo [1/4] 安裝依賴套件...
echo.

echo --- 安裝 Django 後端依賴 ---
cd ..\..\backend
if exist requirements.txt (
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Django 後端依賴安裝失敗
        pause
        exit /b 1
    )
    echo ✅ Django 後端依賴安裝完成
) else (
    echo ⚠️ 找不到 backend\requirements.txt
)
cd ..\..

echo.
echo --- 安裝 FastAPI 服務依賴 ---
cd ..\..\api
if exist requirements.txt (
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ FastAPI 服務依賴安裝失敗
        pause
        exit /b 1
    )
    echo ✅ FastAPI 服務依賴安裝完成
) else (
    echo ⚠️ 找不到 api\requirements.txt
)
cd ..\..

echo.
echo --- 安裝 Streamlit Dashboard 依賴 ---
cd ..\..\frontend
if exist requirements.txt (
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Streamlit Dashboard 依賴安裝失敗
        pause
        exit /b 1
    )
    echo ✅ Streamlit Dashboard 依賴安裝完成
) else (
    echo ⚠️ 找不到 frontend\requirements.txt
)
cd ..\..

echo.
echo ========================================
echo [2/4] 初始化資料庫...
echo ========================================
echo.

cd ..\..\backend

:: 檢查是否有資料庫檔案
if exist db.sqlite3 (
    echo 發現現有資料庫檔案，是否要重新初始化？
    echo 按 Y 重新初始化（將刪除現有資料），按 N 跳過
    choice /C YN /M "請選擇"
    if errorlevel 2 goto skip_migrate
    if errorlevel 1 (
        echo 刪除現有資料庫...
        del db.sqlite3
    )
)

:skip_migrate
echo 執行資料庫遷移...
python manage.py makemigrations
if errorlevel 1 (
    echo ❌ makemigrations 失敗
    pause
    exit /b 1
)

python manage.py migrate
if errorlevel 1 (
    echo ❌ migrate 失敗
    pause
    exit /b 1
)
echo ✅ 資料庫遷移完成

:: 檢查是否已有超級使用者
echo.
echo 檢查是否已有超級使用者...
python manage.py shell -c "from apps.users.models import User; print('已有', User.objects.filter(is_superuser=True).count(), '個超級使用者')" 2>nul
if errorlevel 1 (
    echo 無法檢查超級使用者，請手動執行: python manage.py createsuperuser
) else (
    echo 如需建立超級使用者，請執行: python manage.py createsuperuser
)

cd ..\..

echo.
echo ========================================
echo [3/4] 產生測試資料...
echo ========================================
echo.

cd ..\..\backend

echo 是否要產生測試資料？
echo 按 Y 產生測試資料（股票代碼: 2330, 100 天），按 N 跳過
choice /C YN /M "請選擇"
if errorlevel 2 goto skip_test_data
if errorlevel 1 (
    echo 產生測試資料...
    python manage.py create_test_data --stock-code 2330 --days 100
    if errorlevel 1 (
        echo ⚠️ 測試資料產生失敗（可能已存在）
    ) else (
        echo ✅ 測試資料產生完成
    )
)

:skip_test_data
cd ..\..

echo.
echo ========================================
echo [4/4] 啟動服務選項
echo ========================================
echo.
echo 請選擇要啟動的服務：
echo.
echo 1. 啟動所有服務（Django + FastAPI + Streamlit）
echo 2. 僅啟動 Django 後端
echo 3. 僅啟動 FastAPI 服務
echo 4. 僅啟動 Streamlit Dashboard
echo 5. 退出（手動啟動）
echo.
choice /C 12345 /M "請選擇"

if errorlevel 5 goto end
if errorlevel 4 goto streamlit_only
if errorlevel 3 goto fastapi_only
if errorlevel 2 goto django_only
if errorlevel 1 goto all_services

:all_services
echo.
echo 啟動所有服務...
echo.
echo 將開啟三個視窗：
echo - Django 後端 (http://localhost:8000)
echo - FastAPI 服務 (http://localhost:8001)
echo - Streamlit Dashboard (http://localhost:8501)
echo.
pause

start "Django Backend" cmd /k "cd /d %~dp0..\..\backend && python manage.py runserver"
timeout /t 3 /nobreak >nul

start "FastAPI Service" cmd /k "cd /d %~dp0..\..\api && python main.py"
timeout /t 3 /nobreak >nul

start "Streamlit Dashboard" cmd /k "cd /d %~dp0..\..\frontend && streamlit run app.py"

echo.
echo ✅ 所有服務已啟動！
echo.
echo Django 後端: http://localhost:8000
echo Django Admin: http://localhost:8000/admin
echo FastAPI 服務: http://localhost:8001
echo FastAPI 文檔: http://localhost:8001/docs
echo Streamlit Dashboard: http://localhost:8501
echo.
goto end

:django_only
echo.
echo 啟動 Django 後端...
cd ..\..\backend
start "Django Backend" cmd /k "python manage.py runserver"
echo ✅ Django 後端已啟動: http://localhost:8000
cd ..\..
goto end

:fastapi_only
echo.
echo 啟動 FastAPI 服務...
cd ..\..\api
start "FastAPI Service" cmd /k "python main.py"
echo ✅ FastAPI 服務已啟動: http://localhost:8001
cd ..\..
goto end

:streamlit_only
echo.
echo 啟動 Streamlit Dashboard...
cd ..\..\frontend
start "Streamlit Dashboard" cmd /k "streamlit run app.py"
echo ✅ Streamlit Dashboard 已啟動: http://localhost:8501
cd ..\..
goto end

:end
echo.
echo ========================================
echo 快速啟動完成！
echo ========================================
echo.
echo 服務網址：
echo - Django 後端: http://localhost:8000
echo - Django Admin: http://localhost:8000/admin
echo - FastAPI 服務: http://localhost:8001
echo - FastAPI 文檔: http://localhost:8001/docs
echo - Streamlit Dashboard: http://localhost:8501
echo.
pause

