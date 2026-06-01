#!/bin/bash

echo "========================================"
echo "   研发工时管理系统 - 依赖安装"
echo "========================================"
echo ""

echo "[1/3] 检查 Python 环境..."
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到 Python3，请先安装 Python 3.8+"
    exit 1
fi
python3 --version

echo ""
echo "[2/3] 安装 Python 依赖包..."
cd "$(dirname "$0")/server"
pip3 install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

echo ""
echo "[3/3] 安装完成！"
echo ""
echo "========================================"
echo " 安装成功！现在可以运行 ./start.sh 启动系统"
echo "========================================"
