#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import os
import matplotlib.pyplot as plt

# 中文显示修复
plt.rcParams['font.sans-serif'] = ['Noto Sans CJK SC', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 路径设置
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
sys.path.append(current_dir)

from complete_predictor import PetHealthPredictor

def main():
    # 加载模型
    model_path = os.path.join(project_root, 'models', 'random_forest_v2_tuned.pkl')
    scaler_path = os.path.join(project_root, 'models', 'scaler_v2.pkl')
    
    predictor = PetHealthPredictor(model_path=model_path, scaler_path=scaler_path)
    
    # 测试案例
    test_cases = [
        {
            "name": "健康金毛",
            "file": "result_healthy_v2.png",
            "data": {"ph_value": 6.5, "inflammation_level": 2.0, 
                     "occult_blood": 0, "age": 5, "bristol_score": 4}
        },
        {
            "name": "肠炎风险泰迪",
            "file": "result_unhealthy_v2.png",
            "data": {"ph_value": 7.8, "inflammation_level": 9.5,
                     "occult_blood": 1, "age": 8, "bristol_score": 6}
        }
    ]
    
    # 批量预测
    outputs_dir = os.path.join(project_root, 'outputs', 'figures')
    os.makedirs(outputs_dir, exist_ok=True)
    
    for case in test_cases:
        print(f"\n测试: {case['name']}")
        save_path = os.path.join(outputs_dir, case['file'])
        
        result = predictor.predict_complete(
            **case["data"],
            generate_radar=True,
            save_radar_path=save_path
        )
        
        predictor.print_detailed_report(result)
        print(f"雷达图已保存: {case['file']}")

if __name__ == "__main__":
    main()