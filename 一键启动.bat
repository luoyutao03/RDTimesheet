@echo off
chcp 65001 >nul
title 研发工时管理系统
cd /d "%~dp0"

echo ========================================
echo    研发工时管理系统
echo ========================================
echo.
echo 正在启动服务...
echo.

cd server
python app.py
