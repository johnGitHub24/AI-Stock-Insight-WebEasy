@echo off
echo ========================================
echo 啟動 FastAPI AI 服務
echo ========================================
cd /d %~dp0..\..\api
python main.py
pause

