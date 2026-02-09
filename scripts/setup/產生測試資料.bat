@echo off
chcp 65001 >nul
echo ========================================
echo 產生測試資料
echo ========================================
echo.

cd /d %~dp0..\backend

set STOCK_CODE=2330
set DAYS=100

if not "%1"=="" set STOCK_CODE=%1
if not "%2"=="" set DAYS=%2

echo 股票代碼: %STOCK_CODE%
echo 天數: %DAYS%
echo.

python manage.py create_test_data --stock-code %STOCK_CODE% --days %DAYS%

if errorlevel 1 (
    echo.
    echo ⚠️ 測試資料產生失敗（可能已存在或發生錯誤）
) else (
    echo.
    echo ✅ 測試資料產生完成！
)

echo.
pause

