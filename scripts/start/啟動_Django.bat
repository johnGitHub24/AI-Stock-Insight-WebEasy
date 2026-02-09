@echo off
echo ========================================
echo 啟動 Django 後端服務
echo ========================================
cd /d %~dp0..\..\backend
python manage.py runserver
pause

