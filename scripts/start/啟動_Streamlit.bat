@echo off
echo ========================================
echo 啟動 Streamlit Dashboard
echo ========================================
cd /d %~dp0..\..\frontend
streamlit run app.py
pause

