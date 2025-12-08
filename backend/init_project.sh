#!/bin/bash

# Django 后端项目初始化脚本
# 用于快速搭建项目结构

echo "=========================================="
echo "Django 后端项目初始化"
echo "=========================================="
echo ""

# 检查 Python 版本
echo "检查 Python 版本..."
python3 --version

if [ $? -ne 0 ]; then
    echo "❌ 错误: 未找到 Python3"
    exit 1
fi

echo ""
echo "=========================================="
echo "步骤 1: 创建虚拟环境"
echo "=========================================="

# 创建虚拟环境
python3 -m venv venv

echo "✓ 虚拟环境创建完成"
echo ""

echo "激活虚拟环境："
echo "  source venv/bin/activate"
echo ""

echo "=========================================="
echo "步骤 2: 安装依赖"
echo "=========================================="
echo ""
echo "运行以下命令："
echo "  source venv/bin/activate"
echo "  pip install -r requirements.txt"
echo ""

echo "=========================================="
echo "步骤 3: 创建 Django 项目"
echo "=========================================="
echo ""
echo "安装完成后运行："
echo "  django-admin startproject config ."
echo ""

echo "=========================================="
echo "步骤 4: 创建 Django Apps"
echo "=========================================="
echo ""
echo "依次创建以下 apps："
echo "  python manage.py startapp users"
echo "  python manage.py startapp pets"
echo "  python manage.py startapp predictions"
echo ""

echo "=========================================="
echo "完成后的目录结构："
echo "=========================================="
echo ""
echo "backend/"
echo "├── venv/                    # 虚拟环境"
echo "├── config/                  # Django 配置"
echo "│   ├── settings.py"
echo "│   ├── urls.py"
echo "│   └── wsgi.py"
echo "├── users/                   # 用户 app"
echo "├── pets/                    # 宠物 app"
echo "├── predictions/             # 预测 app"
echo "├── ml_service/              # 模型服务（手动创建）"
echo "├── media/                   # 媒体文件（自动创建）"
echo "├── manage.py"
echo "└── requirements.txt"
echo ""

echo "=========================================="
echo "使用说明"
echo "=========================================="
echo ""
echo "这个脚本只创建了虚拟环境"
echo "接下来请手动执行上述命令来完成项目初始化"
echo ""
echo "或者直接使用我为你准备好的完整项目文件！"
echo ""
