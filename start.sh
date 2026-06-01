#!/bin/bash

echo "========================================"
echo "   研发工时管理系统 - 启动中..."
echo "========================================"
echo ""

cd "$(dirname "$0")"

echo "[1/2] 启动后端服务..."
cd server
nohup python3 app.py > ../backend.log 2>&1 &
BACKEND_PID=$!
echo "后端服务 PID: $BACKEND_PID"
cd ..

sleep 3

echo "[2/2] 启动前端服务..."
cd web
nohup python3 server.py > ../frontend.log 2>&1 &
FRONTEND_PID=$!
echo "前端服务 PID: $FRONTEND_PID"
cd ..

sleep 2

echo ""
echo "========================================"
echo "  ✅ 系统启动成功！"
echo "========================================"
echo ""
echo "  请在浏览器打开: http://127.0.0.1:3000"
echo ""
echo "  测试账号:"
echo "    管理员:  admin / admin123"
echo "    员工:    user1 / 123456"
echo "    经理:    manager / 123456"
echo ""
echo "  停止服务: ./stop.sh"
echo "========================================"
echo ""

# 保存 PID
echo $BACKEND_PID > backend.pid
echo $FRONTEND_PID > frontend.pid

# 尝试打开浏览器
if command -v open &> /dev/null; then
    open http://127.0.0.1:3000
elif command -v xdg-open &> /dev/null; then
    xdg-open http://127.0.0.1:3000
fi
