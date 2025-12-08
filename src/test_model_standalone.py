# -*- coding: utf-8 -*-
import os
import sys
import joblib
import numpy as np
import sklearn

# 检查 sklearn 版本，防止版本不匹配
print(f"🐍 Python 环境: {sys.executable}")
print(f"📦 Scikit-learn 版本: {sklearn.__version__}")

def test_model():
    print("\n" + "="*50)
    print("🛠️  独立模型功能测试程序")
    print("="*50)

    # ---------------------------------------------------------
    # 1. 智能定位路径 (无论你在哪里运行，都能找到 models 文件夹)
    # ---------------------------------------------------------
    current_dir = os.path.dirname(os.path.abspath(__file__)) # 获取当前脚本所在目录
    project_root = os.path.dirname(current_dir) # 获取上一级目录 (fubei_cup)
    models_dir = os.path.join(project_root, 'models')

    model_path = os.path.join(models_dir, 'random_forest_v2_tuned.pkl')
    scaler_path = os.path.join(models_dir, 'scaler_v2.pkl')

    print(f"📂 正在寻找模型文件...\n   路径: {model_path}")

    if not os.path.exists(model_path):
        print("❌ 错误: 找不到模型文件！请先运行训练脚本。")
        return

    # ---------------------------------------------------------
    # 2. 尝试加载模型和标准化器
    # ---------------------------------------------------------
    try:
        print("⏳ 正在加载模型 (joblib)...")
        model = joblib.load(model_path)
        print("   ✅ 模型加载成功！")
        print(f"   📋 模型类型: {type(model).__name__}")
        
        # 尝试打印模型参数（确认是真的模型）
        if hasattr(model, 'n_estimators'):
            print(f"   🌲 树的数量: {model.n_estimators}")
            print(f"   🔢 特征数量: {model.n_features_in_}")

    except Exception as e:
        print(f"❌ 模型加载失败 (可能是文件损坏或版本不兼容): \n{e}")
        return

    try:
        print("⏳ 正在加载标准化器...")
        scaler = joblib.load(scaler_path)
        print("   ✅ 标准化器加载成功！")
    except Exception as e:
        print(f"⚠️ 警告: 标准化器加载失败 ({e})，测试将使用原始数据继续...")
        scaler = None

    # ---------------------------------------------------------
    # 3. 功能测试：模拟一次预测
    # ---------------------------------------------------------
    print("\n🧪 正在进行模拟预测测试...")
    
    # 构造一条假数据 (5个特征)
    # [pH值, 炎症水平, 隐血, 年龄, 布里斯托评分]
    sample_data = np.array([[7.2, 5.0, 1, 8, 6]]) 
    
    print(f"   输入数据 (Raw): {sample_data}")

    try:
        # 如果有标准化器，先标准化
        if scaler:
            input_data = scaler.transform(sample_data)
            print(f"   输入数据 (Scaled): {input_data.round(2)}")
        else:
            input_data = sample_data

        # 预测类别
        prediction = model.predict(input_data)
        # 预测概率
        proba = model.predict_proba(input_data)

        print("\n" + "-"*30)
        print(f"🎉 测试成功！模型运行正常。")
        print(f"👉 预测结果 (Class): {prediction[0]}")
        print(f"👉 置信度分布: {proba[0].round(3)}")
        print("-"*30)

    except Exception as e:
        print(f"❌ 预测过程出错: {e}")
        print("请检查输入数据的特征数量是否与模型训练时一致。")

if __name__ == "__main__":
    test_model()