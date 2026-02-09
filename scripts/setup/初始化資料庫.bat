@echo off
chcp 65001 >nul
echo ========================================
echo 初始化資料庫
echo ========================================
echo.

cd /d %~dp0..\backend

echo 執行 makemigrations...
python manage.py makemigrations
if errorlevel 1 (
    echo ❌ makemigrations 失敗
    pause
    exit /b 1
)

echo.
echo 執行 migrate...
python manage.py migrate
if errorlevel 1 (
    echo ❌ migrate 失敗
    pause
    exit /b 1
)

echo.
echo ✅ 資料庫遷移完成！
echo.
echo 如需建立超級使用者，請執行：
echo   python manage.py createsuperuser
echo.
pause

