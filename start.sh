#!/bin/bash
export PATH=$HOME/local_node/bin:$PATH
echo "🚀 Khởi động Backend API..."
cd backend
source venv/bin/activate
uvicorn api:app --port 8000 --host 0.0.0.0 &
BACKEND_PID=$!

echo "🚀 Khởi động Frontend Dev Server..."
cd ../frontend
$HOME/local_node/bin/npm run dev &
FRONTEND_PID=$!

echo "✅ Đã khởi động cả hai server."
echo "🔹 Backend API: http://localhost:8000"
echo "🔹 Frontend App: http://localhost:5173"
echo "Nhấn Ctrl+C để dừng."

trap "kill $BACKEND_PID $FRONTEND_PID; exit" INT TERM
wait
