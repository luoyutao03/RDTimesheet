@echo off
chcp 65001 >nul
echo ========================================
echo    研发工时管理系统 - 依赖安装
echo ========================================
echo.

echo [1/3] 检查 Python 环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到 Python，请先安装 Python 3.8+
    pause
    exit /b 1
)
python --version

echo.
echo [2/3] 安装 Python 依赖包...
cd /d "%~dp0server"
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

echo.
echo [3/3] 安装完成！
echo.
echo ========================================
echo  安装成功！现在可以运行 start.bat 启动系统
echo ========================================
echo.
pause
