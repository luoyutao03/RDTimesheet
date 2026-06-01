# 优化版打包脚本
$ErrorActionPreference = "Stop"

# 设置项目路径
$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$VenvPath = Join-Path $ProjectRoot "venv"
$ServerPath = Join-Path $ProjectRoot "server"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  研发工时管理系统 - 优化打包" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 1. 激活虚拟环境并安装依赖
Write-Host "[1/4] 安装项目依赖..." -ForegroundColor Yellow
$ActivateScript = Join-Path $VenvPath "Scripts\Activate.ps1"
$PythonExe = Join-Path $VenvPath "Scripts\python.exe"
$PipExe = Join-Path $VenvPath "Scripts\pip.exe"
$PyInstallerExe = Join-Path $VenvPath "Scripts\pyinstaller.exe"

# 激活虚拟环境并安装依赖
& $PipExe install -r "$ServerPath\requirements.txt"
& $PipExe install pyinstaller

Write-Host "依赖安装完成！" -ForegroundColor Green

# 2. 清理旧的打包文件
Write-Host ""
Write-Host "[2/4] 清理旧文件..." -ForegroundColor Yellow
if (Test-Path "$ServerPath\build") {
    Remove-Item -Path "$ServerPath\build" -Recurse -Force
}
if (Test-Path "$ServerPath\dist") {
    Remove-Item -Path "$ServerPath\dist" -Recurse -Force
}

# 3. 创建优化的spec文件
Write-Host ""
Write-Host "[3/4] 优化打包配置..." -ForegroundColor Yellow
$SpecContent = @"
# -*- mode: python ; coding: utf-8 -*-

import os
import sys

block_cipher = None

a = Analysis(
    [r'app.py'],
    pathex=[r'$ServerPath'],
    binaries=[],
    datas=[(r'..\web', r'web')],
    hiddenimports=[
        'flask',
        'flask_cors',
        'flask_sqlalchemy',
        'sqlalchemy',
        'sqlalchemy.sql.default_comparator',
        'sqlalchemy.dialects.sqlite',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'tkinter',
        'matplotlib',
        'pandas',
        'numpy',
        'scipy',
        'PIL',
        'pytest',
        'unittest',
        'email',
        'http.server',
        'distutils',
        'multiprocessing',
        'asyncio',
        'concurrent',
        'curses',
        'lib2to3',
        'logging.config',
        'html',
        'xmlrpc',
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='RDTimesheet-Server',
    debug=False,
    bootloader_ignore_signals=False,
    strip=True,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,
)
"@

$SpecPath = Join-Path $ServerPath "RDTimesheet-Server.spec"
$SpecContent | Out-File -FilePath $SpecPath -Encoding utf8

# 4. 执行打包
Write-Host ""
Write-Host "[4/4] 开始打包（可能需要几分钟）..." -ForegroundColor Yellow
Set-Location -Path $ServerPath
& $PyInstallerExe --clean "RDTimesheet-Server.spec"

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "  打包完成！" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""

$DistPath = Join-Path $ServerPath "dist"
if (Test-Path $DistPath) {
    $Files = Get-ChildItem $DistPath
    foreach ($File in $Files) {
        $Size = [math]::Round($File.Length / 1MB, 2)
        Write-Host "  - $($File.Name) : ${Size}MB" -ForegroundColor Cyan
    }
    Write-Host ""
    Write-Host "文件位置: $DistPath" -ForegroundColor Yellow
    Write-Host ""
} else {
    Write-Host "打包失败！请检查错误信息。" -ForegroundColor Red
}

Write-Host "按任意键退出..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
