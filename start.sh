#!/bin/bash

# CreativeForge 启动脚本
# Local AI Creative Generation Assistant

set -e

echo "╔══════════════════════════════════════════════════════════╗"
echo "║                    CreativeForge                         ║"
echo "║         本地AI创意生成助手 - Local AI Creative           ║"
echo "╚══════════════════════════════════════════════════════════╝"
echo ""

# 检查Python版本
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}' | cut -d. -f1,2)
REQUIRED_VERSION="3.8"

if [ "$(printf '%s\n' "$REQUIRED_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" != "$REQUIRED_VERSION" ]; then 
    echo "❌ 错误: 需要Python 3.8或更高版本，当前版本: $PYTHON_VERSION"
    exit 1
fi

echo "✅ Python版本检查通过: $PYTHON_VERSION"

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "📦 创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
echo "🔄 激活虚拟环境..."
source venv/bin/activate

# 安装依赖
echo "📥 安装依赖..."
pip install -q -r requirements.txt

# 检查Ollama
echo "🔍 检查Ollama服务..."
if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo "✅ Ollama已连接"
else
    echo "⚠️  警告: Ollama未连接，请确保Ollama已安装并运行"
    echo "   安装指南: https://ollama.com/download"
fi

# 检查ComfyUI
echo "🔍 检查ComfyUI服务..."
if curl -s http://localhost:8188/system_stats > /dev/null 2>&1; then
    echo "✅ ComfyUI已连接"
else
    echo "⚠️  警告: ComfyUI未连接，请确保ComfyUI已安装并运行"
    echo "   安装指南: https://github.com/comfyanonymous/ComfyUI"
fi

# 创建输出目录
mkdir -p outputs

echo ""
echo "🚀 启动CreativeForge..."
echo ""

# 启动应用
python main.py
