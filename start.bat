@echo off
chcp 65001 >nul
title 研发工时管理系统

echo ========================================
echo    研发工时管理系统 - 启动中...
echo ========================================
echo.

cd /d "%~dp0"

echo [1/2] 启动后端服务...
start "后端服务" cmd /k "cd /d %~dp0server && python app.py"

timeout /t 3 /nobreak >nul

echo [2/2] 启动前端服务...
start "前端服务" cmd /k "cd /d %~dp0web && python server.py"

timeout /t 2 /nobreak >nul

echo.
echo ========================================
echo  ✅ 系统启动成功！
echo ========================================
echo.
echo  请在浏览器打开: http://127.0.0.1:3000
echo.
echo  测试账号:
echo    管理员:  admin / admin123
echo    员工:    user1 / 123456
echo    经理:    manager / 123456
echo.
echo  关闭本窗口不会停止服务
echo  如需停止，请关闭弹出的两个 cmd 窗口
echo ========================================
echo.

start "" http://127.0.0.1:3000

pause
