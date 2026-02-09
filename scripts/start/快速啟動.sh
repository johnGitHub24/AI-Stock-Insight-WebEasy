#!/bin/bash

echo "========================================"
echo "AI Stock Insight WebEasy 快速啟動腳本"
echo "========================================"
echo ""

cd "$(dirname "$0")"

# 步驟 1: 安裝依賴
echo "[1/4] 安裝依賴套件..."
echo ""

echo "--- 安裝 Django 後端依賴 ---"
cd backend
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ Django 後端依賴安裝失敗"
        exit 1
    fi
    echo "✅ Django 後端依賴安裝完成"
else
    echo "⚠️ 找不到 backend/requirements.txt"
fi
cd ..

echo ""
echo "--- 安裝 FastAPI 服務依賴 ---"
cd api
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ FastAPI 服務依賴安裝失敗"
        exit 1
    fi
    echo "✅ FastAPI 服務依賴安裝完成"
else
    echo "⚠️ 找不到 api/requirements.txt"
fi
cd ..

echo ""
echo "--- 安裝 Streamlit Dashboard 依賴 ---"
cd frontend
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ Streamlit Dashboard 依賴安裝失敗"
        exit 1
    fi
    echo "✅ Streamlit Dashboard 依賴安裝完成"
else
    echo "⚠️ 找不到 frontend/requirements.txt"
fi
cd ..

echo ""
echo "========================================"
echo "[2/4] 初始化資料庫..."
echo "========================================"
echo ""

cd backend

# 檢查是否有資料庫檔案
if [ -f "db.sqlite3" ]; then
    echo "發現現有資料庫檔案，是否要重新初始化？"
    read -p "按 Y 重新初始化（將刪除現有資料），按 N 跳過 [Y/N]: " choice
    if [ "$choice" = "Y" ] || [ "$choice" = "y" ]; then
        echo "刪除現有資料庫..."
        rm db.sqlite3
    else
        echo "跳過資料庫初始化"
        cd ..
        goto skip_migrate
    fi
fi

echo "執行資料庫遷移..."
python manage.py makemigrations
if [ $? -ne 0 ]; then
    echo "❌ makemigrations 失敗"
    exit 1
fi

python manage.py migrate
if [ $? -ne 0 ]; then
    echo "❌ migrate 失敗"
    exit 1
fi
echo "✅ 資料庫遷移完成"

echo ""
echo "如需建立超級使用者，請執行: python manage.py createsuperuser"

cd ..

echo ""
echo "========================================"
echo "[3/4] 產生測試資料..."
echo "========================================"
echo ""

cd backend

echo "是否要產生測試資料？"
read -p "按 Y 產生測試資料（股票代碼: 2330, 100 天），按 N 跳過 [Y/N]: " choice
if [ "$choice" = "Y" ] || [ "$choice" = "y" ]; then
    echo "產生測試資料..."
    python manage.py create_test_data --stock-code 2330 --days 100
    if [ $? -ne 0 ]; then
        echo "⚠️ 測試資料產生失敗（可能已存在）"
    else
        echo "✅ 測試資料產生完成"
    fi
fi

cd ..

echo ""
echo "========================================"
echo "[4/4] 啟動服務選項"
echo "========================================"
echo ""
echo "請選擇要啟動的服務："
echo ""
echo "1. 啟動所有服務（Django + FastAPI + Streamlit）"
echo "2. 僅啟動 Django 後端"
echo "3. 僅啟動 FastAPI 服務"
echo "4. 僅啟動 Streamlit Dashboard"
echo "5. 退出（手動啟動）"
echo ""
read -p "請選擇 [1-5]: " choice

case $choice in
    1)
        echo ""
        echo "啟動所有服務..."
        echo ""
        echo "將開啟三個終端視窗："
        echo "- Django 後端 (http://localhost:8000)"
        echo "- FastAPI 服務 (http://localhost:8001)"
        echo "- Streamlit Dashboard (http://localhost:8501)"
        echo ""
        
        cd backend
        gnome-terminal -- bash -c "python manage.py runserver; exec bash" 2>/dev/null || \
        xterm -e "python manage.py runserver" 2>/dev/null || \
        osascript -e 'tell app "Terminal" to do script "cd '"$(pwd)"' && python manage.py runserver"' 2>/dev/null || \
        echo "請手動在新終端執行: cd backend && python manage.py runserver"
        cd ..
        
        sleep 3
        
        cd api
        gnome-terminal -- bash -c "python main.py; exec bash" 2>/dev/null || \
        xterm -e "python main.py" 2>/dev/null || \
        osascript -e 'tell app "Terminal" to do script "cd '"$(pwd)"' && python main.py"' 2>/dev/null || \
        echo "請手動在新終端執行: cd api && python main.py"
        cd ..
        
        sleep 3
        
        cd frontend
        gnome-terminal -- bash -c "streamlit run app.py; exec bash" 2>/dev/null || \
        xterm -e "streamlit run app.py" 2>/dev/null || \
        osascript -e 'tell app "Terminal" to do script "cd '"$(pwd)"' && streamlit run app.py"' 2>/dev/null || \
        echo "請手動在新終端執行: cd frontend && streamlit run app.py"
        cd ..
        
        echo ""
        echo "✅ 所有服務已啟動！"
        ;;
    2)
        echo ""
        echo "啟動 Django 後端..."
        cd backend
        python manage.py runserver &
        echo "✅ Django 後端已啟動: http://localhost:8000"
        cd ..
        ;;
    3)
        echo ""
        echo "啟動 FastAPI 服務..."
        cd api
        python main.py &
        echo "✅ FastAPI 服務已啟動: http://localhost:8001"
        cd ..
        ;;
    4)
        echo ""
        echo "啟動 Streamlit Dashboard..."
        cd frontend
        streamlit run app.py &
        echo "✅ Streamlit Dashboard 已啟動: http://localhost:8501"
        cd ..
        ;;
    5)
        echo "退出"
        ;;
esac

echo ""
echo "========================================"
echo "快速啟動完成！"
echo "========================================"
echo ""
echo "服務網址："
echo "- Django 後端: http://localhost:8000"
echo "- Django Admin: http://localhost:8000/admin"
echo "- FastAPI 服務: http://localhost:8001"
echo "- FastAPI 文檔: http://localhost:8001/docs"
echo "- Streamlit Dashboard: http://localhost:8501"
echo ""

