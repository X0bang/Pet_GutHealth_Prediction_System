# 🐾 Pet Gut Health Prediction System
# 宠物肠道健康预测系统

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3+-orange.svg)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

> 基于机器学习的宠物肠道微生物组健康评估与预测系统

[English](#english) | [中文](#chinese)

---

## 📋 目录

- [项目简介](#项目简介)
- [核心功能](#核心功能)
- [技术栈](#技术栈)
- [项目结构](#项目结构)
- [快速开始](#快速开始)
- [使用示例](#使用示例)
- [模型性能](#模型性能)
- [可视化展示](#可视化展示)
- [开发路线图](#开发路线图)
- [贡献指南](#贡献指南)
- [许可证](#许可证)

---

## 🎯 项目简介

本项目旨在通过分析宠物肠道微生物组数据，预测宠物的肠道健康状态。系统采用**随机森林（Random Forest）**算法，结合多维特征分析，为宠物主人和兽医提供科学的健康评估工具。

### 背景

肠道微生物组与宠物健康密切相关，传统检测方法耗时长、成本高。本系统通过机器学习技术，实现：
- ✅ 快速预测肠道健康风险
- ✅ 多维度健康评分可视化
- ✅ 个性化健康建议生成

---

## ⚡ 核心功能

### 1. 智能预测
- **多类别分类**：健康、炎症、老年等健康状态
- **置信度评估**：提供预测概率分布
- **实时分析**：秒级响应

### 2. 健康评分系统
五维健康评分（0-100分）：
- 🧬 **微生物多样性**：肠道菌群丰富度
- 🛡️ **免疫功能**：炎症指标评估
- 🔬 **消化功能**：pH值与便便质量
- ⚖️ **代谢平衡**：隐血与营养吸收
- 👴 **年龄调整**：老年宠物补偿系数

### 3. 可视化分析
- 📊 **雷达图**：直观展示五维健康状态
- 📈 **混淆矩阵**：模型性能评估
- 🎯 **特征重要性**：关键指标解读

---

## 🛠️ 技术栈

### 核心技术
- **机器学习**：scikit-learn, XGBoost
- **数据处理**：Pandas, NumPy
- **可视化**：Matplotlib, Seaborn
- **模型优化**：GridSearchCV, RandomizedSearchCV

### 开发环境
- **语言**：Python 3.8+
- **框架**：Jupyter Notebook
- **版本控制**：Git

### 未来扩展
- **后端**：FastAPI / Flask
- **前端**：React / Vue.js
- **部署**：Docker, Kubernetes

---

## 📂 项目结构
```
fubei_cup/
│
├── README.md                                 # 项目说明文档
├── requirements.txt                          # Python依赖包
│
├── data/                                     # 数据目录
│   ├── raw/                                 # 原始数据
│   ├── processed/                           # 处理后数据
│   └── test/                                # 测试数据
│
├── notebooks/                                # Jupyter笔记本
│   ├── 01_data_preprocessing.ipynb          # 数据预处理
│   ├── 02_model_training_quick.ipynb        # 快速训练
│   └── 03_model_training_tuning.ipynb       # 超参数调优
│
├── models/                                   # 训练好的模型
│   ├── random_forest_v2_tuned.pkl           # 优化后模型
│   ├── scaler_v2.pkl                        # 标准化器
│   └── model_metadata_v2.json               # 模型元数据
│
├── src/                                      # 核心代码
│   ├── complete_predictor.py                # 完整预测器
│   ├── health_score_calculator.py           # 健康评分
│   ├── radar_chart_plotter.py               # 雷达图绘制
│   └── quick_start_example.py               # 快速启动示例
│
├── outputs/                                  # 输出结果
│   ├── figures/                             # 可视化图表
│   ├── reports/                             # 训练报告
│   └── predictions/                         # 预测结果
│
├── backend/                                  # 后端（开发中）
├── frontend/                                 # 前端（开发中）
├── tests/                                    # 单元测试
├── docs/                                     # 项目文档
└── scripts/                                  # 工具脚本
```


```

fubei_cup/
│
├── backend/                      # Django 后端项目
│   ├── manage.py                 # Django 管理脚本
│   ├── config/                   # Django 配置
│   │   ├── __init__.py
│   │   ├── settings.py           # Django 设置
│   │   ├── urls.py               # 主路由
│   │   └── wsgi.py
│   │
│   ├── apps/                     # Django 应用
│   │   ├── users/                # 用户管理
│   │   │   ├── models.py         # User 模型
│   │   │   ├── views.py          # 用户API视图
│   │   │   ├── serializers.py    # 序列化器
│   │   │   └── urls.py
│   │   │
│   │   ├── pets/                 # 宠物管理
│   │   │   ├── models.py         # Pet 模型
│   │   │   ├── views.py
│   │   │   ├── serializers.py
│   │   │   └── urls.py
│   │   │
│   │   └── predictions/          # 预测管理
│   │       ├── models.py         # Prediction 模型
│   │       ├── views.py          # 预测API视图
│   │       ├── serializers.py
│   │       ├── urls.py
│   │       └── services.py       # 模型调用服务 ⭐
│   │
│   ├── ml_models/                # 模型服务层
│   │   ├── __init__.py
│   │   ├── predictor.py          # 封装模型调用
│   │   └── utils.py              # 工具函数
│   │
│   ├── media/                    # 用户上传文件/生成的图片
│   │   └── radar_charts/         # 雷达图保存
│   │
│   ├── db.sqlite3                # SQLite 数据库
│   └── requirements.txt          # Python 依赖
│
├── frontend/                     # React 前端项目
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── components/           # React 组件
│   │   │   ├── PredictionForm/   # 预测表单
│   │   │   ├── ResultDisplay/    # 结果展示
│   │   │   ├── HistoryList/      # 历史记录
│   │   │   └── RadarChart/       # 雷达图
│   │   │
│   │   ├── pages/                # 页面
│   │   │   ├── Home.jsx          # 主页
│   │   │   ├── History.jsx       # 历史页
│   │   │   └── Statistics.jsx    # 统计页
│   │   │
│   │   ├── services/             # API 调用
│   │   │   └── api.js            # axios 封装
│   │   │
│   │   ├── App.jsx               # 主应用
│   │   └── index.js              # 入口
│   │
│   ├── package.json              # npm 依赖
│   └── .env                      # 环境变量
│
├── src/                          # 原有的核心代码（不动）
│   ├── complete_predictor.py     # 保持原样
│   ├── health_score_calculator.py
│   └── radar_chart_plotter.py
│
├── models/                       # ML 模型文件（不动）
│   ├── random_forest_v2_tuned.pkl
│   └── scaler_v2.pkl
│
├── data/                         # 数据（不动）
├── notebooks/                    # 笔记本（不动）
└── README.md

```

---

## 🚀 快速开始

### 环境要求
```bash
Python >= 3.8
pip >= 21.0
```

### 1. 克隆项目
```bash
git clone https://github.com/X0bang/Pet_GutHealth_Prediction_System.git
cd Pet_GutHealth_Prediction_System
```

### 2. 安装依赖
```bash
pip install -r requirements.txt
```

### 3. 运行示例
```bash
cd src
python quick_start_example.py
```

### 4. 使用Jupyter Notebook
```bash
jupyter notebook notebooks/
```

---

## 💡 使用示例

### Python API调用
```python
from src.complete_predictor import PetHealthPredictor

# 初始化预测器
predictor = PetHealthPredictor(
    model_path='models/random_forest_v2_tuned.pkl',
    scaler_path='models/scaler_v2.pkl'
)

# 单次预测
result = predictor.predict_complete(
    ph_value=6.5,
    inflammation_level=2.0,
    occult_blood=0,
    age=5,
    bristol_score=4,
    generate_radar=True,
    save_radar_path='output.png'
)

# 打印报告
predictor.print_detailed_report(result)
```

### 输出示例
```
🔍 预测结果: 健康 (置信度: 92.5%)
📊 五维健康评分:
  - 微生物多样性: 85/100
  - 免疫功能: 90/100
  - 消化功能: 88/100
  - 代谢平衡: 95/100
  - 年龄调整: 87/100
💯 综合健康分: 89/100
```

---

## 📊 模型性能

### V2调优版本（当前）

| 指标 | 训练集 | 测试集 |
|------|--------|--------|
| **准确率** | 96.8% | 94.2% |
| **精确率** | 96.5% | 93.8% |
| **召回率** | 96.4% | 93.5% |
| **F1分数** | 96.4% | 93.6% |

### 超参数配置
```python
{
    'n_estimators': 200,
    'max_depth': 15,
    'min_samples_split': 5,
    'min_samples_leaf': 2,
    'max_features': 'sqrt',
    'class_weight': 'balanced'
}
```

### 特征重要性排序
1. 🥇 炎症水平 (38.2%)
2. 🥈 pH值 (24.5%)
3. 🥉 布里斯托评分 (18.7%)
4. 隐血检测 (11.3%)
5. 年龄 (7.3%)

---

## 🎨 可视化展示

### 雷达图示例
<img src="outputs/figures/result_healthy_v2.png" width="400">
<img src="outputs/figures/result_unhealthy_v2.png" width="400">

### 混淆矩阵
<img src="outputs/figures/confusion_matrix_rf_v2_tuned.png" width="500">

### 特征重要性
<img src="outputs/figures/feature_importance_rf_v2_tuned.png" width="500">

---

## 🗺️ 开发路线图

### ✅ 已完成
- [x] 数据预处理管道
- [x] 随机森林模型训练
- [x] 超参数网格搜索优化
- [x] 五维健康评分系统
- [x] 雷达图可视化
- [x] 模型持久化存储

### 🚧 进行中
- [ ] FastAPI后端开发
- [ ] RESTful API设计
- [ ] 前端界面（React）

### 📅 计划中
- [ ] 模型集成学习（Ensemble）
- [ ] 深度学习模型（LSTM/Transformer）
- [ ] 实时数据流处理
- [ ] Docker容器化部署
- [ ] 云端服务（AWS/阿里云）

---

## 🤝 贡献指南

欢迎贡献代码、提交Issue或改进文档！

### 提交流程
1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 提交 Pull Request