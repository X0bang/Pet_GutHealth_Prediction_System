"""
宠物肠道健康完整预测系统
Complete Pet Gut Health Prediction System

整合功能:
1. 4分类预测 (使用训练好的Random Forest模型)
2. 5D健康评分计算 (基于生理规则)
3. 雷达图可视化

Author: Bang
Date: 2024-12
"""

import os
import sys
import joblib  # <--- 关键修改: 使用 joblib 替代 pickle
import numpy as np
import pandas as pd
from typing import List, Dict, Tuple, Optional

# --- 路径设置 ---
# 获取当前脚本所在目录 (src)
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
# 获取项目根目录 (fubei_cup)
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)
# 将 src 目录加入路径，确保能导入其他模块
sys.path.append(CURRENT_DIR)

# 尝试导入依赖模块 (如果模块不存在，给出友善提示)
try:
    from health_score_calculator import HealthScoreCalculator
    from radar_chart_plotter import RadarChartPlotter
except ImportError as e:
    print(f"❌ 模块导入失败: {e}")
    print("请确保 health_score_calculator.py 和 radar_chart_plotter.py 都在 src 目录下。")
    sys.exit(1)


class PetHealthPredictor:
    """
    宠物肠道健康完整预测系统
    
    功能流程:
    输入 → 4分类预测 → 5D评分计算 → 雷达图生成 → 健康建议
    """
    
    def __init__(
        self,
        model_path: Optional[str] = None,
        scaler_path: Optional[str] = None
    ):
        """
        初始化预测系统
        """
        
        # --- 1. 自动构建绝对路径 (防止找不到文件) ---
        if model_path is None:
            model_path = os.path.join(PROJECT_ROOT, 'models', 'random_forest_v2_tuned.pkl')
        if scaler_path is None:
            scaler_path = os.path.join(PROJECT_ROOT, 'models', 'scaler_v2.pkl')

        print(f"📂 系统初始化路径:")
        print(f"   Model:  {model_path}")
        print(f"   Scaler: {scaler_path}")
        
        # --- 2. 加载模型 (使用 joblib) ---
        print("⏳ 正在加载模型...")
        try:
            # 关键修改: 直接用 joblib 加载路径，不需要 open()
            self.classifier = joblib.load(model_path)
            print(f"✓ 4分类模型加载成功")
            # 验证模型属性
            if hasattr(self.classifier, 'n_estimators'):
                print(f"  (Trees: {self.classifier.n_estimators})")
        except Exception as e:
            print(f"❌ 模型加载失败: {e}")
            self.classifier = None
        
        # --- 3. 加载标准化器 ---
        try:
            self.scaler = joblib.load(scaler_path)
            print(f"✓ 数据标准化器加载成功")
        except Exception as e:
            print(f"⚠ 标准化器加载失败: {e}")
            self.scaler = None
        
        # --- 4. 初始化子模块 ---
        self.score_calculator = HealthScoreCalculator()
        print("✓ 5D评分计算器初始化完成")
        
        self.radar_plotter = RadarChartPlotter()
        print("✓ 雷达图绘制器初始化完成")
        
        print("\n" + "=" * 80)
        print("✓ 宠物肠道健康预测系统初始化完成")
        print("=" * 80 + "\n")
    
    def predict_classification(
        self,
        ph_value: float,
        inflammation_level: float,
        occult_blood: int,
        age: int,
        bristol_score: int
    ) -> Tuple[str, float, np.ndarray]:
        """
        预测4分类标签
        """
        
        if self.classifier is None:
            return ("Unknown", 0.0, np.array([0.25, 0.25, 0.25, 0.25]))
        
        # 准备输入特征
        features = np.array([[
            ph_value,
            inflammation_level,
            occult_blood,
            age,
            bristol_score
        ]])
        
        # 数据标准化
        if self.scaler is not None:
            # 注意: 如果训练时有特征名警告，这里忽略即可
            features_scaled = self.scaler.transform(features)
        else:
            features_scaled = features
        
        # 预测
        prediction = self.classifier.predict(features_scaled)[0]
        probabilities = self.classifier.predict_proba(features_scaled)[0]
        confidence = float(np.max(probabilities))
        
        return prediction, confidence, probabilities
    
    def predict_complete(
        self,
        ph_value: float,
        inflammation_level: float,
        occult_blood: int,
        age: int,
        bristol_score: int,
        generate_radar: bool = True,
        save_radar_path: Optional[str] = None
    ) -> Dict:
        """
        完整预测流程
        """
        
        print("\n" + "=" * 80)
        print("开始健康评估...")
        print("=" * 80)
        
        # 1. 输入验证
        print("\n📋 输入参数:")
        print(f"  pH值: {ph_value}")
        print(f"  炎症水平: {inflammation_level}")
        print(f"  隐血: {'阳性' if occult_blood == 1 else '阴性'}")
        print(f"  年龄: {age}岁")
        print(f"  布里斯托分型: {bristol_score}型")
        
        # 2. 4分类预测
        print("\n⏳ 正在进行4分类预测...")
        classification, confidence, probabilities = self.predict_classification(
            ph_value, inflammation_level, occult_blood, age, bristol_score
        )
        
        type_map = {
            'Type_I_Perfect': 'Ⅰ型-完美型',
            'Type_II_Immune_Active': 'Ⅱ型-免疫激活型',
            'Type_III_Fermentation_Deficit': 'Ⅲ型-发酵不足型',
            'Type_IV_Severe_Dysbiosis': 'Ⅳ型-严重紊乱型'
        }
        
        print(f"✓ 分类结果: {type_map.get(classification, classification)}")
        print(f"  置信度: {confidence:.1%}")
        
        # 3. 5D评分计算
        print("\n⏳ 正在计算5D健康评分...")
        scores_5d = self.score_calculator.calculate_all_scores(
            ph_value, inflammation_level, occult_blood, age, bristol_score
        )
        
        print("✓ 5D评分计算完成:")
        for key, value in scores_5d.items():
            name = self.score_calculator.dimension_names[key]
            level, _ = self.score_calculator.get_score_interpretation(value)
            print(f"  {name}: {value:.1f}/100 ({level})")
        
        avg_score = np.mean(list(scores_5d.values()))
        print(f"\n  综合评分: {avg_score:.1f}/100")
        
        # 4. 生成雷达图
        radar_path = None
        if generate_radar:
            print("\n⏳ 正在生成雷达图...")
            
            if save_radar_path is None:
                # 自动生成文件名 (使用绝对路径)
                figures_dir = os.path.join(PROJECT_ROOT, 'outputs', 'figures')
                os.makedirs(figures_dir, exist_ok=True)
                
                from datetime import datetime
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                save_radar_path = os.path.join(figures_dir, f'health_radar_{timestamp}.png')
            
            try:
                # 确保路径目录存在
                os.makedirs(os.path.dirname(save_radar_path), exist_ok=True)
                
                self.radar_plotter.plot_single_radar(
                    scores=scores_5d,
                    classification=classification,
                    confidence=confidence,
                    save_path=save_radar_path,
                    show_plot=False
                )
                radar_path = save_radar_path
                print(f"✓ 雷达图已保存至: {radar_path}")
            except Exception as e:
                print(f"⚠ 雷达图生成失败: {e}")
        
        # 5. 生成健康建议
        recommendations = self._generate_recommendations(
            classification, scores_5d, ph_value, inflammation_level, 
            occult_blood, bristol_score
        )
        
        # 6. 整合结果
        result = {
            'input_parameters': {
                'pH_Value': ph_value,
                'Inflammation_Level': inflammation_level,
                'Occult_Blood': occult_blood,
                'Age': age,
                'Bristol_Score': bristol_score
            },
            'classification': {
                'type': classification,
                'type_chinese': type_map.get(classification, classification),
                'confidence': confidence,
                'probabilities': {
                    'Type_I': probabilities[0] if len(probabilities) > 0 else 0,
                    'Type_II': probabilities[1] if len(probabilities) > 1 else 0,
                    'Type_III': probabilities[2] if len(probabilities) > 2 else 0,
                    'Type_IV': probabilities[3] if len(probabilities) > 3 else 0
                }
            },
            'scores_5d': scores_5d,
            'overall_score': avg_score,
            'recommendations': recommendations,
            'radar_chart_path': radar_path
        }
        
        print("\n" + "=" * 80)
        print("✓ 健康评估完成")
        print("=" * 80 + "\n")
        
        return result
    
    def _generate_recommendations(
        self,
        classification: str,
        scores_5d: Dict[str, float],
        ph_value: float,
        inflammation_level: float,
        occult_blood: int,
        bristol_score: int
    ) -> List[str]:
        """
        根据评估结果生成健康建议
        """
        
        recommendations = []
        
        # 基于分类的建议
        if classification == 'Type_I_Perfect':
            recommendations.append("✓ 肠道健康状况极佳，请继续保持当前的饮食和护理方案")
        elif classification == 'Type_II_Immune_Active':
            recommendations.append("⚠ 检测到免疫激活状态，建议:")
            recommendations.append("  - 咨询兽医，评估是否需要抗炎治疗")
            recommendations.append("  - 考虑添加益生菌补充剂")
            recommendations.append("  - 减少高脂食物摄入")
        elif classification == 'Type_III_Fermentation_Deficit':
            recommendations.append("⚠ 检测到发酵不足，建议:")
            recommendations.append("  - 增加膳食纤维摄入")
            recommendations.append("  - 补充益生元和益生菌")
            recommendations.append("  - 定期监测肠道健康")
        elif classification == 'Type_IV_Severe_Dysbiosis':
            recommendations.append("❌ 检测到严重紊乱，强烈建议:")
            recommendations.append("  - 立即就诊兽医进行详细检查")
            recommendations.append("  - 可能需要药物干预")
            recommendations.append("  - 严格遵循兽医的治疗方案")
        
        # 基于具体指标的建议
        if inflammation_level > 7:
            recommendations.append("⚠ 炎症水平较高，需要密切关注")
        
        if occult_blood == 1:
            recommendations.append("❌ 检测到隐血，建议尽快就诊检查")
        
        if abs(ph_value - 6.5) > 1.0:
            if ph_value < 6.0:
                recommendations.append("⚠ pH偏酸，可能存在发酵过度")
            elif ph_value > 7.5:
                recommendations.append("⚠ pH偏碱，可能存在蛋白腐败")
        
        if bristol_score in [1, 2]:
            recommendations.append("⚠ 粪便偏硬，建议增加水分和纤维摄入")
        elif bristol_score in [6, 7]:
            recommendations.append("⚠ 粪便偏软或腹泻，建议调整饮食并观察")
        
        # 基于5D评分的建议
        for key, score in scores_5d.items():
            if score < 60:
                name = self.score_calculator.dimension_names[key]
                recommendations.append(f"⚠ {name}评分较低({score:.1f})，需要重点关注")
        
        return recommendations
    
    def print_detailed_report(self, result: Dict):
        """
        打印详细的评估报告
        """
        
        print("\n" + "=" * 80)
        print("【宠物肠道健康评估报告】")
        print("=" * 80)
        
        # 输入参数
        print("\n📋 检测参数:")
        params = result['input_parameters']
        print(f"  pH值: {params['pH_Value']}")
        print(f"  炎症水平: {params['Inflammation_Level']}")
        print(f"  隐血: {'阳性 ❌' if params['Occult_Blood'] == 1 else '阴性 ✓'}")
        print(f"  年龄: {params['Age']}岁")
        print(f"  布里斯托分型: {params['Bristol_Score']}型")
        
        # 分类结果
        print("\n🏷️  肠道功能分类:")
        classification = result['classification']
        print(f"  类型: {classification['type_chinese']}")
        print(f"  置信度: {classification['confidence']:.1%}")
        
        # 5D评分
        print("\n📊 五维健康评分:")
        scores = result['scores_5d']
        for key, value in scores.items():
            name = self.score_calculator.dimension_names[key]
            level, desc = self.score_calculator.get_score_interpretation(value)
            print(f"  {name}: {value:.1f}/100 ({level})")
        
        print(f"\n  综合评分: {result['overall_score']:.1f}/100")
        
        # 健康建议
        print("\n💡 健康建议:")
        for rec in result['recommendations']:
            print(f"  {rec}")
        
        # 雷达图路径
        if result.get('radar_chart_path'):
            print(f"\n📈 雷达图已保存: {result['radar_chart_path']}")
        
        print("\n" + "=" * 80)
# ============================================================================
# 便捷函数：用于 Django 集成
# ============================================================================

# 全局单例实例
_predictor_instance = None

def get_predictor():
    """获取预测器单例"""
    global _predictor_instance
    if _predictor_instance is None:
        _predictor_instance = PetHealthPredictor()
    return _predictor_instance

def predict_complete(ph_value, inflammation_level, occult_blood, age, bristol_score):
    """
    便捷预测函数（用于 Django 后端调用）
    
    参数:
        ph_value: pH值
        inflammation_level: 炎症水平
        occult_blood: 隐血（0/1）
        age: 年龄
        bristol_score: 布里斯托分型
        
    返回:
        dict: 包含完整预测结果的字典
    """
    predictor = get_predictor()
    return predictor.predict_complete(
        ph_value=ph_value,
        inflammation_level=inflammation_level,
        occult_blood=occult_blood,
        age=age,
        bristol_score=bristol_score,
        generate_radar=True
    )

# 初始化预测器（导入时自动加载模型）
print("正在初始化宠物肠道健康预测系统...")
_predictor_instance = PetHealthPredictor()
