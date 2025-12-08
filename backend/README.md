# 🐾 宠物肠道健康评估系统 - Django 后端

基于 Django + Django REST Framework 构建的 RESTful API 后端服务。

## 📋 功能特性

- ✅ 用户认证（Django Session Auth）
- ✅ 宠物信息管理
- ✅ 肠道健康预测评估
- ✅ 预测历史记录
- ✅ 数据统计分析
- ✅ 雷达图自动生成

## 🛠️ 技术栈

- Python 3.10+
- Django 4.2
- Django REST Framework 3.14
- SQLite（开发）
- scikit-learn（ML模型）

## 🚀 快速开始

### 1. 创建虚拟环境

\`\`\`bash
python3 -m venv venv
source venv/bin/activate
\`\`\`

### 2. 安装依赖

\`\`\`bash
pip install -r requirements.txt
\`\`\`

### 3. 配置 settings.py

确保 \`config/settings.py\` 中的路径正确：

\`\`\`python
PROJECT_ROOT = BASE_DIR.parent  # 应该指向 fubei_cup/
ML_MODEL_PATH = PROJECT_ROOT / 'models' / 'random_forest_v2_tuned.pkl'
ML_SCALER_PATH = PROJECT_ROOT / 'models' / 'scaler_v2.pkl'
\`\`\`

### 4. 数据库迁移

\`\`\`bash
python manage.py makemigrations
python manage.py migrate
\`\`\`

### 5. 创建测试用户

\`\`\`bash
python manage.py shell
\`\`\`

在 Python shell 中：

\`\`\`python
from django.contrib.auth import get_user_model
User = get_user_model()

# 创建测试用户
User.objects.create_user(username='test1', password='test123', email='test1@example.com')
User.objects.create_user(username='test2', password='test123', email='test2@example.com')

# 创建管理员
User.objects.create_superuser(username='admin', password='admin123', email='admin@example.com')

exit()
\`\`\`

### 6. 启动服务器

\`\`\`bash
python manage.py runserver 0.0.0.0:8000
\`\`\`

## 📡 API 接口

### 认证

\`\`\`
POST   /api/auth/login/      登录
POST   /api/auth/logout/     登出
GET    /api/auth/me/         获取当前用户
GET    /api/auth/check/      检查登录状态
\`\`\`

### 宠物管理

\`\`\`
GET    /api/pets/            获取我的宠物列表
POST   /api/pets/            创建宠物
GET    /api/pets/{id}/       获取宠物详情
PUT    /api/pets/{id}/       更新宠物
DELETE /api/pets/{id}/       删除宠物
\`\`\`

### 预测评估

\`\`\`
POST   /api/predictions/predict/        执行预测
GET    /api/predictions/                获取历史记录
GET    /api/predictions/{id}/           获取预测详情
GET    /api/predictions/statistics/     获取统计数据
\`\`\`

## 🧪 测试

\`\`\`bash
# 登录
curl -c cookies.txt -X POST http://localhost:8000/api/auth/login/ \\
  -H "Content-Type: application/json" \\
  -d '{"username":"test1","password":"test123"}'

# 预测
curl -b cookies.txt -X POST http://localhost:8000/api/predictions/predict/ \\
  -H "Content-Type: application/json" \\
  -d '{
    "ph_value": 6.5,
    "inflammation_level": 2.0,
    "occult_blood": 0,
    "age": 5,
    "bristol_score": 4
  }'
\`\`\`

## 📝 项目结构

\`\`\`
backend/
├── config/              # Django 配置
├── users/               # 用户认证 app
├── pets/                # 宠物管理 app
├── predictions/         # 预测评估 app
├── ml_service.py        # ML 模型服务层
├── media/               # 媒体文件（雷达图等）
├── manage.py            # Django 管理脚本
└── requirements.txt     # 依赖列表
\`\`\`

## 📞 问题反馈

如有问题请联系开发团队。
