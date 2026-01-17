#!/bin/bash

# Relax Talk 快速启动脚本

echo "🚀 Relax Talk - AI情感陪伴智能体 快速启动"
echo "=============================================="

# 检查Python版本
echo -n "检查Python版本... "
python_version=$(python3 --version 2>&1 | awk '{print $2}' | cut -d. -f1,2)
required_version="3.7"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" = "$required_version" ]; then
    echo "✅ Python $python_version"
else
    echo "❌ 需要Python 3.7+，当前版本: $python_version"
    exit 1
fi

# 检查虚拟环境
if [ -d "venv" ]; then
    echo "✅ 虚拟环境已存在"
else
    echo "📦 创建虚拟环境..."
    python3 -m venv venv
    echo "✅ 虚拟环境创建完成"
fi

# 激活虚拟环境
echo "🔧 激活虚拟环境..."
source venv/bin/activate

# 安装依赖
echo "📥 安装依赖包..."
pip install -r requirements.txt

# 检查.env文件
if [ -f ".env" ]; then
    echo "✅ .env配置文件已存在"
    # 检查API密钥是否已设置
    if grep -q "ZHIPU_API_KEY=your_api_key_here" .env; then
        echo "⚠️  警告: .env文件中的API密钥仍为默认值"
        echo "   请编辑 .env 文件，填入你的智谱AI API密钥"
        echo "   然后重新运行此脚本"
        echo ""
        echo "📝 获取API密钥步骤："
        echo "   1. 访问 https://open.bigmodel.cn/"
        echo "   2. 注册并完成实名认证"
        echo "   3. 进入'API密钥'页面创建密钥"
        exit 1
    else
        echo "✅ API密钥已配置"
    fi
else
    echo "⚠️  未找到 .env 文件"
    echo "📋 从模板创建 .env 文件..."
    cp .env.example .env
    echo ""
    echo "📝 请按照以下步骤操作："
    echo "   1. 编辑 .env 文件: nano .env"
    echo "   2. 填入你的智谱AI API密钥"
    echo "   3. 重新运行此脚本"
    echo ""
    echo "🌐 获取API密钥: https://open.bigmodel.cn/"
    exit 1
fi

echo ""
echo "🎉 环境配置完成！"
echo "=============================================="
echo ""
echo "🚀 启动程序..."
echo ""

# 启动程序
python main.py
