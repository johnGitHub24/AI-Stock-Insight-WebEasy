@echo off
chcp 65001 >nul
echo ========================================
echo 安裝所有依賴套件
echo ========================================
echo.

cd /d %~dp0..\..

echo [1/3] 安裝 Django 後端依賴...
cd backend
if exist requirements.txt (
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ 安裝失敗
        pause
        exit /b 1
    )
    echo ✅ Django 後端依賴安裝完成
) else (
    echo ❌ 找不到 requirements.txt
)
cd ..

echo.
echo [2/3] 安裝 FastAPI 服務依賴...
cd api
if exist requirements.txt (
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ 安裝失敗
        pause
        exit /b 1
    )
    echo ✅ FastAPI 服務依賴安裝完成
) else (
    echo ❌ 找不到 requirements.txt
)
cd ..

echo.
echo [3/3] 安裝 Streamlit Dashboard 依賴...
cd frontend
if exist requirements.txt (
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ 安裝失敗
        pause
        exit /b 1
    )
    echo ✅ Streamlit Dashboard 依賴安裝完成
) else (
    echo ❌ 找不到 requirements.txt
)
cd ..

echo.
echo ========================================
echo ✅ 所有依賴安裝完成！
echo ========================================
pause

