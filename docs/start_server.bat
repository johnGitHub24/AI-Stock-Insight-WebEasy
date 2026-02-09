@echo off
chcp 65001 >nul
echo ========================================
echo 啟動文件伺服器
echo ========================================
echo.

cd /d %~dp0

echo 啟動 HTTP 伺服器...
echo.
echo ⚠️  重要：必須使用 HTTP 伺服器才能預覽檔案！
echo.
echo 文件將在以下網址提供：
echo   http://localhost:8080/index.html
echo   http://localhost:8080/html/markdown_viewer.html
echo   http://localhost:8080/html/system_architecture.html
echo.
echo 預覽檔案範例：
echo   http://localhost:8080/html/markdown_viewer.html?file=architecture/system_architecture_v1.md
echo   http://localhost:8080/html/markdown_viewer.html?file=diagrams/system_architecture.mmd
echo.
echo 按 Ctrl+C 停止伺服器
echo.

python -m http.server 8080

