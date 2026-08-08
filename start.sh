#!/bin/bash

# Math Dataset Pipeline - 启动脚本

echo "================================"
echo "Math Dataset Pipeline 启动器"
echo "================================"

# 检查 Python 版本
PYTHON_VERSION=$(python3 --version 2>&1)
if [ $? -ne 0 ]; then
    echo "错误：未找到 Python 3"
    exit 1
fi

echo "使用 Python: $PYTHON_VERSION"

# 虚拟环境检查
if [ ! -d "venv" ]; then
    echo "创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
source venv/bin/activate

# 安装依赖
echo "检查并安装依赖..."
pip install -q -r requirements.txt

# 创建必要目录
mkdir -p logs data problems conditions properties solutions reasonings experiences

# 启动服务
echo ""
echo "启动 FastAPI 服务..."
echo "访问地址：http://localhost:8000"
echo "API 文档：http://localhost:8000/docs"
echo ""

uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
