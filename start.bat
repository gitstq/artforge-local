@echo off
chcp 65001 >nul

REM CreativeForge 启动脚本 (Windows)
REM Local AI Creative Generation Assistant

echo ╔══════════════════════════════════════════════════════════╗
echo ║                    CreativeForge                         ║
echo ║         本地AI创意生成助手 - Local AI Creative           ║
echo ╚══════════════════════════════════════════════════════════╝
echo.

REM 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 错误: 未找到Python，请安装Python 3.8或更高版本
    echo    下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM 创建虚拟环境
if not exist "venv" (
    echo 📦 创建虚拟环境...
    python -m venv venv
)

REM 激活虚拟环境
echo 🔄 激活虚拟环境...
call venv\Scripts\activate.bat

REM 安装依赖
echo 📥 安装依赖...
pip install -q -r requirements.txt

REM 检查Ollama
echo 🔍 检查Ollama服务...
curl -s http://localhost:11434/api/tags >nul 2>&1
if errorlevel 1 (
    echo ⚠️  警告: Ollama未连接，请确保Ollama已安装并运行
    echo    安装指南: https://ollama.com/download
) else (
    echo ✅ Ollama已连接
)

REM 检查ComfyUI
echo 🔍 检查ComfyUI服务...
curl -s http://localhost:8188/system_stats >nul 2>&1
if errorlevel 1 (
    echo ⚠️  警告: ComfyUI未连接，请确保ComfyUI已安装并运行
    echo    安装指南: https://github.com/comfyanonymous/ComfyUI
) else (
    echo ✅ ComfyUI已连接
)

REM 创建输出目录
if not exist "outputs" mkdir outputs

echo.
echo 🚀 启动CreativeForge...
echo.

REM 启动应用
python main.py

pause
