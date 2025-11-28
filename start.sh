#!/bin/bash

# Speedtest 网页工具启动脚本

echo "🚀 启动 Speedtest 网页工具..."

# 检查 Python 3 是否安装
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误: Python 3 未安装，请先安装 Python 3"
    exit 1
fi

# 创建虚拟环境（如果不存在）
if [ ! -d "venv" ]; then
    echo "📦 创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
echo "🔄 激活虚拟环境..."
source venv/bin/activate

# 安装 Python 依赖
echo "📦 安装 Python 依赖..."
pip install -r requirements.txt

# 启动 Flask 应用
echo "🌐 启动网页应用..."
echo "应用将在 http://localhost:5000 启动"
echo "按 Ctrl+C 停止应用"
echo ""

python app.py