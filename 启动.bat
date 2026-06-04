@echo off
chcp 65001 >nul
cd /d %~dp0

:: 检查虚拟环境
if exist .venv\Scripts\python.exe (
    .venv\Scripts\python main.py
) else (
    echo 未找到虚拟环境，尝试使用系统 Python...
    python main.py
)

if errorlevel 1 (
    echo.
    echo 启动失败，请检查是否已安装依赖：pip install -r requirements.txt
    pause
)
