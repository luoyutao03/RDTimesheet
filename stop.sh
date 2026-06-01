#!/bin/bash

echo "正在停止服务..."

if [ -f backend.pid ]; then
    kill $(cat backend.pid) 2>/dev/null
    rm -f backend.pid
    echo "后端服务已停止"
fi

if [ -f frontend.pid ]; then
    kill $(cat frontend.pid) 2>/dev/null
    rm -f frontend.pid
    echo "前端服务已停止"
fi

pkill -f "python.*app.py" 2>/dev/null
pkill -f "python.*server.py" 2>/dev/null

echo "服务已全部停止"
