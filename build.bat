@echo off
chcp 65001 >nul
echo ========================================
echo    研发工时管理系统 - 打包程序
echo ========================================
echo.

cd /d "%~dp0server"

echo [1/3] 检查 PyInstaller...
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo 正在安装 PyInstaller...
    pip install pyinstaller -i https://pypi.tuna.tsinghua.edu.cn/simple
)

echo.
echo [2/3] 开始打包后端程序...
pyinstaller --onefile --name="RDTimesheet-Server" --add-data="../web;web" app.py

echo.
echo [3/3] 清理临时文件...
if exist build rmdir /s /q build
del /q *.spec

echo.
echo ========================================
echo  ✅ 打包完成！
echo ========================================
echo  可执行文件位置: server\dist\
echo.
echo  使用说明:
echo  1. 将 dist 文件夹内的文件复制到目标位置
echo  2. 运行 RDTimesheet-Server.exe
echo  3. 浏览器打开 http://127.0.0.1:3000
echo ========================================
echo.
pause
