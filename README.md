fubei_cup/                                    # 项目根目录
│
├── README.md                                 # 项目说明文档
├── requirements.txt                          # Python依赖包列表
├── .gitignore                               # Git忽略文件
│
├── data/                                     # 数据目录
│   ├── raw/                                 # 原始数据（不修改）
│   │   └── fubei_project_dataset.csv
│   ├── processed/                           # 处理后的数据
│   │   └── processed_pet_microbiome_data.csv
│   └── test/                                # 测试数据集
│       └── test_samples.csv
│
├── notebooks/                                # Jupyter Notebook目录
│   ├── 01_data_preprocessing.ipynb          # Step 1: 数据预处理
│   ├── 02_model_training_quick.ipynb        # Step 2a: 快速训练
│   ├── 03_model_training_tuning.ipynb       # Step 2b: 超参数调优
│   ├── 04_model_evaluation.ipynb            # Step 3: 模型评估
│   ├── 05_visualization.ipynb               # Step 4: 可视化
│   └── .ipynb_checkpoints/
│
├── models/                                   # 模型存储目录
│   ├── random_forest_v1.pkl                 # 随机森林模型
│   ├── xgboost_v1.pkl                       # XGBoost模型（可选）
│   ├── scaler.pkl                           # 标准化器
│   ├── feature_names.json                   # 特征列表
│   └── model_metadata.json                  # 模型元信息（准确率、训练时间等）
│
├── src/                                      # 核心代码目录（Python模块）
│   ├── __init__.py
│   ├── preprocessing.py                     # 数据预处理函数
│   ├── feature_engineering.py               # 特征工程函数
│   ├── model_training.py                    # 模型训练函数
│   ├── model_evaluation.py                  # 模型评估函数
│   ├── visualization.py                     # 可视化函数
│   └── prediction.py                        # 预测接口（供后端调用）
│
├── outputs/                                  # 输出文件目录
│   ├── figures/                             # 图表
│   │   ├── confusion_matrix.png
│   │   ├── feature_importance.png
│   │   ├── radar_charts/
│   │   │   ├── sample_1001.png
│   │   │   └── sample_1002.png
│   │   └── Five-dimensional_health_score_comparison.png
│   ├── reports/                             # 报告
│   │   ├── model_performance_report.pdf
│   │   └── training_log.txt
│   └── predictions/                         # 预测结果
│       └── batch_predictions.csv
│
├── backend/                                  # 后端目录（FastAPI/Flask）
│   ├── __init__.py
│   ├── main.py                              # 后端入口
│   ├── api/                                 # API路由
│   │   ├── __init__.py
│   │   ├── predict.py                       # 预测接口
│   │   └── health.py                        # 健康检查接口
│   ├── models/                              # 数据模型（Pydantic）
│   │   ├── __init__.py
│   │   └── schemas.py                       # 请求/响应模型
│   ├── services/                            # 业务逻辑
│   │   ├── __init__.py
│   │   └── prediction_service.py            # 预测服务
│   ├── utils/                               # 工具函数
│   │   ├── __init__.py
│   │   └── model_loader.py                  # 模型加载器
│   └── requirements.txt                     # 后端依赖
│
├── frontend/                                 # 前端目录（React/Vue）
│   ├── public/
│   ├── src/
│   │   ├── components/                      # 组件
│   │   │   ├── PetInfoForm.jsx             # 宠物信息表单
│   │   │   ├── RadarChart.jsx              # 雷达图组件
│   │   │   └── ResultDisplay.jsx           # 结果展示
│   │   ├── pages/                          # 页面
│   │   │   ├── Home.jsx
│   │   │   └── Prediction.jsx
│   │   ├── services/                       # API调用
│   │   │   └── api.js
│   │   └── App.jsx
│   ├── package.json
│   └── README.md
│
├── tests/                                    # 测试目录
│   ├── test_preprocessing.py
│   ├── test_model.py
│   └── test_api.py
│
├── docs/                                     # 文档目录
│   ├── algorithm_design.md                  # 算法设计文档
│   ├── api_documentation.md                 # API文档
│   └── deployment_guide.md                  # 部署指南
│
└── scripts/                                  # 脚本目录
    ├── train_model.sh                       # 一键训练脚本
    ├── export_model.py                      # 模型导出脚本
    └── generate_test_data.py                # 生成测试数据