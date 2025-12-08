"""
宠物肠道健康 - 5D评分计算器
Five-Dimensional Health Score Calculator

基于生理规则计算五个维度的健康评分：
1. 消化力 (Digestive Power)
2. 免疫力 (Immunity)
3. 黏膜完整性 (Mucosal Integrity)
4. 排便规律性 (Bowel Regularity)
5. 菌群多样性 (Microbiota Diversity)
"""

import numpy as np
from typing import Dict, Tuple


class HealthScoreCalculator:
    """
    5D健康评分计算器
    
    输入：5个生化指标
    - pH值 (pH_Value)
    - 炎症水平 (Inflammation_Level)
    - 隐血 (Occult_Blood: 0/1)
    - 年龄 (Age)
    - 布里斯托分型 (Bristol_Score: 1-7)
    
    输出：5个健康评分（0-100）
    """
    
    def __init__(self):
        """初始化计算器"""
        self.dimension_names = {
            'digestive_power': '消化力',
            'immunity': '免疫力',
            'mucosal_integrity': '黏膜完整性',
            'bowel_regularity': '排便规律性',
            'microbiota_diversity': '菌群多样性'
        }
    
    def calculate_all_scores(
        self,
        ph_value: float,
        inflammation_level: float,
        occult_blood: int,
        age: int,
        bristol_score: int
    ) -> Dict[str, float]:
        """
        计算所有5个维度的评分
        
        Parameters:
        -----------
        ph_value : float
            粪便pH值 (范围: 3-10, 正常: 6.5-7.5)
        inflammation_level : float
            炎症水平/钙卫蛋白 (范围: 0-15, 正常: 0-3)
        occult_blood : int
            隐血 (0=阴性, 1=阳性)
        age : int
            年龄（岁）
        bristol_score : int
            布里斯托粪便分型 (1-7, 理想: 3-5)
        
        Returns:
        --------
        Dict[str, float]
            包含5个维度评分的字典
        """
        
        scores = {
            'digestive_power': self._calculate_digestive_power(
                ph_value, bristol_score, age
            ),
            'immunity': self._calculate_immunity(
                inflammation_level, occult_blood
            ),
            'mucosal_integrity': self._calculate_mucosal_integrity(
                inflammation_level, occult_blood
            ),
            'bowel_regularity': self._calculate_bowel_regularity(
                bristol_score, ph_value, occult_blood
            ),
            'microbiota_diversity': self._calculate_microbiota_diversity(
                ph_value, inflammation_level, bristol_score, occult_blood
            )
        }
        
        return scores
    
    def _calculate_digestive_power(
        self,
        ph: float,
        bristol: int,
        age: int
    ) -> float:
        """
        计算消化力评分
        
        权重分配:
        - pH值: 50% (消化酶活性的关键)
        - 布里斯托分型: 35% (消化产物的直接表现)
        - 年龄: 15% (消化功能随年龄变化)
        
        评分逻辑:
        - pH最优值为6.5，偏离越大评分越低
        - 布里斯托理想值为4，偏离越大评分越低
        - 年龄在2-10岁为最佳，过小或过老评分降低
        """
        
        # === pH评分 (0-100) ===
        ph_deviation = abs(ph - 6.5)
        if ph_deviation <= 0.5:
            ph_score = 100
        elif ph_deviation <= 1.0:
            # 轻微偏离：线性下降到80分
            ph_score = 100 - (ph_deviation - 0.5) * 40
        elif ph_deviation <= 2.0:
            # 中度偏离：线性下降到20分
            ph_score = 80 - (ph_deviation - 1.0) * 60
        else:
            # 严重偏离：快速下降
            ph_score = max(0, 20 - (ph_deviation - 2.0) * 10)
        
        # === 布里斯托评分 (0-100) ===
        bristol_deviation = abs(bristol - 4)
        bristol_score_map = {0: 100, 1: 80, 2: 50, 3: 20}
        bristol_score = bristol_score_map.get(bristol_deviation, 20)
        
        # === 年龄评分 (0-100) ===
        if age <= 1:
            # 幼年：消化系统未成熟
            age_score = 70
        elif age <= 10:
            # 成年：消化功能最佳
            age_score = 100
        elif age <= 15:
            # 老年：消化功能开始下降
            age_score = 80
        else:
            # 高龄：消化功能显著下降
            age_score = 60
        
        # === 加权计算 ===
        final_score = (
            ph_score * 0.50 +
            bristol_score * 0.35 +
            age_score * 0.15
        )
        
        return round(np.clip(final_score, 0, 100), 2)
    
    def _calculate_immunity(
        self,
        inflammation: float,
        occult_blood: int
    ) -> float:
        """
        计算免疫力评分
        
        权重分配:
        - 炎症水平: 70% (免疫系统活性的主要指标)
        - 隐血: 30% (黏膜损伤的次要指标)
        
        评分逻辑:
        - 炎症呈U型曲线：过低（免疫不足）和过高（过度激活）都不好
        - 最佳炎症范围: 1.0-3.0
        - 隐血阳性严重降低评分
        """
        
        # === 炎症评分 (U型曲线) ===
        if inflammation < 1.0:
            # 炎症过低：免疫功能不足
            inflammation_score = 40 + inflammation * 40
        elif inflammation <= 3.0:
            # 理想范围：适度的免疫激活
            inflammation_score = 80 + (3.0 - inflammation) * 10
        elif inflammation <= 5.0:
            # 中度炎症：免疫过度激活
            inflammation_score = 80 - (inflammation - 3.0) * 20
        elif inflammation <= 10.0:
            # 高炎症：严重免疫失调
            inflammation_score = 40 - (inflammation - 5.0) * 6
        else:
            # 极高炎症：危险状态
            inflammation_score = max(0, 10 - (inflammation - 10.0) * 2)
        
        # === 隐血评分 ===
        # 隐血阳性表示黏膜损伤，免疫功能受损
        occult_blood_score = 100 if occult_blood == 0 else 30
        
        # === 加权计算 ===
        final_score = (
            inflammation_score * 0.70 +
            occult_blood_score * 0.30
        )
        
        return round(np.clip(final_score, 0, 100), 2)
    
    def _calculate_mucosal_integrity(
        self,
        inflammation: float,
        occult_blood: int
    ) -> float:
        """
        计算黏膜完整性评分
        
        权重分配:
        - 炎症水平: 60% (炎症破坏黏膜)
        - 隐血: 40% (黏膜损伤的直接证据)
        
        评分逻辑:
        - 炎症越高，黏膜损伤越严重
        - 隐血阳性表示黏膜明确损伤
        """
        
        # === 炎症评分 ===
        if inflammation <= 2.0:
            # 低炎症：黏膜基本完整
            inflammation_score = 100 - inflammation * 5
        elif inflammation <= 5.0:
            # 中度炎症：黏膜开始受损
            inflammation_score = 90 - (inflammation - 2.0) * 20
        elif inflammation <= 10.0:
            # 高炎症：黏膜严重受损
            inflammation_score = 30 - (inflammation - 5.0) * 4
        else:
            # 极高炎症：黏膜破坏严重
            inflammation_score = max(0, 10 - (inflammation - 10.0) * 2)
        
        # === 隐血评分 ===
        # 隐血阳性是黏膜损伤的直接证据
        occult_blood_score = 100 if occult_blood == 0 else 20
        
        # === 加权计算 ===
        final_score = (
            inflammation_score * 0.60 +
            occult_blood_score * 0.40
        )
        
        return round(np.clip(final_score, 0, 100), 2)
    
    def _calculate_bowel_regularity(
        self,
        bristol: int,
        ph: float,
        occult_blood: int
    ) -> float:
        """
        计算排便规律性评分
        
        权重分配:
        - 布里斯托分型: 50% (排便状态的直接指标)
        - pH值: 35% (肠道蠕动的间接指标)
        - 隐血: 15% (肠道功能异常的警示)
        
        评分逻辑:
        - 布里斯托理想值为4，偏离表示蠕动异常
        - pH偏离表示发酵或腐败异常
        """
        
        # === 布里斯托评分 ===
        bristol_deviation = abs(bristol - 4)
        bristol_score_map = {
            0: 100,  # 完美
            1: 85,   # 优秀
            2: 60,   # 一般
            3: 30    # 较差
        }
        bristol_score = bristol_score_map.get(bristol_deviation, 10)
        
        # === pH评分 ===
        ph_deviation = abs(ph - 6.5)
        if ph_deviation <= 0.5:
            ph_score = 100
        elif ph_deviation <= 1.5:
            ph_score = 100 - (ph_deviation - 0.5) * 50
        else:
            ph_score = max(0, 50 - (ph_deviation - 1.5) * 25)
        
        # === 隐血评分 ===
        occult_blood_score = 100 if occult_blood == 0 else 40
        
        # === 加权计算 ===
        final_score = (
            bristol_score * 0.50 +
            ph_score * 0.35 +
            occult_blood_score * 0.15
        )
        
        return round(np.clip(final_score, 0, 100), 2)
    
    def _calculate_microbiota_diversity(
        self,
        ph: float,
        inflammation: float,
        bristol: int,
        occult_blood: int
    ) -> float:
        """
        计算菌群多样性评分
        
        权重分配:
        - pH值: 35% (菌群代谢的核心指标)
        - 炎症水平: 30% (菌群失衡的表现)
        - 布里斯托分型: 25% (菌群功能的体现)
        - 隐血: 10% (严重失衡的警示)
        
        评分逻辑:
        - 综合所有指标评估微生态平衡
        - pH最优值6.5，表示菌群代谢平衡
        """
        
        # === pH评分 ===
        ph_deviation = abs(ph - 6.5)
        if ph_deviation <= 0.3:
            ph_score = 100
        elif ph_deviation <= 0.8:
            ph_score = 100 - (ph_deviation - 0.3) * 60
        elif ph_deviation <= 1.5:
            ph_score = 70 - (ph_deviation - 0.8) * 50
        else:
            ph_score = max(0, 35 - (ph_deviation - 1.5) * 20)
        
        # === 炎症评分 ===
        if inflammation <= 3.0:
            inflammation_score = 100 - inflammation * 10
        elif inflammation <= 7.0:
            inflammation_score = 70 - (inflammation - 3.0) * 10
        else:
            inflammation_score = max(0, 30 - (inflammation - 7.0) * 10)
        
        # === 布里斯托评分 ===
        bristol_deviation = abs(bristol - 4)
        bristol_score = max(0, 100 - bristol_deviation * 25)
        
        # === 隐血评分 ===
        occult_blood_score = 100 if occult_blood == 0 else 30
        
        # === 加权计算 ===
        final_score = (
            ph_score * 0.35 +
            inflammation_score * 0.30 +
            bristol_score * 0.25 +
            occult_blood_score * 0.10
        )
        
        return round(np.clip(final_score, 0, 100), 2)
    
    def get_score_interpretation(self, score: float) -> Tuple[str, str]:
        """
        获取评分的文字解释
        
        Parameters:
        -----------
        score : float
            评分（0-100）
        
        Returns:
        --------
        Tuple[str, str]
            (等级, 描述)
        """
        if score >= 90:
            return ("优秀", "该维度健康状况极佳")
        elif score >= 75:
            return ("良好", "该维度健康状况良好")
        elif score >= 60:
            return ("一般", "该维度存在轻微问题")
        elif score >= 40:
            return ("较差", "该维度需要关注")
        else:
            return ("差", "该维度存在严重问题")
    
    def generate_report(
        self,
        ph_value: float,
        inflammation_level: float,
        occult_blood: int,
        age: int,
        bristol_score: int
    ) -> Dict:
        """
        生成完整的5D健康报告
        
        Returns:
        --------
        Dict
            包含评分、等级和建议的完整报告
        """
        
        scores = self.calculate_all_scores(
            ph_value, inflammation_level, occult_blood, age, bristol_score
        )
        
        report = {
            'scores': scores,
            'interpretations': {},
            'overall_score': round(np.mean(list(scores.values())), 2),
            'input_parameters': {
                'pH_Value': ph_value,
                'Inflammation_Level': inflammation_level,
                'Occult_Blood': occult_blood,
                'Age': age,
                'Bristol_Score': bristol_score
            }
        }
        
        # 为每个维度添加解释
        for key, score in scores.items():
            level, description = self.get_score_interpretation(score)
            report['interpretations'][key] = {
                'score': score,
                'level': level,
                'description': description,
                'chinese_name': self.dimension_names[key]
            }
        
        return report


# ============================================================================
# 使用示例
# ============================================================================

if __name__ == "__main__":
    
    print("=" * 80)
    print("宠物肠道健康 5D评分计算器 - 测试")
    print("=" * 80)
    
    # 创建计算器实例
    calculator = HealthScoreCalculator()
    
    # 测试案例1：健康宠物
    print("\n【测试案例1：健康宠物】")
    print("-" * 80)
    report1 = calculator.generate_report(
        ph_value=6.5,
        inflammation_level=2.0,
        occult_blood=0,
        age=5,
        bristol_score=4
    )
    
    print(f"输入参数：pH=6.5, 炎症=2.0, 隐血=0, 年龄=5岁, 布里斯托=4")
    print(f"\n综合评分: {report1['overall_score']}/100")
    print("\n5D评分详情:")
    for key, info in report1['interpretations'].items():
        print(f"  {info['chinese_name']}: {info['score']:.1f} ({info['level']}) - {info['description']}")
    
    # 测试案例2：不健康宠物
    print("\n" + "=" * 80)
    print("【测试案例2：不健康宠物】")
    print("-" * 80)
    report2 = calculator.generate_report(
        ph_value=7.8,
        inflammation_level=9.5,
        occult_blood=1,
        age=8,
        bristol_score=6
    )
    
    print(f"输入参数：pH=7.8, 炎症=9.5, 隐血=1, 年龄=8岁, 布里斯托=6")
    print(f"\n综合评分: {report2['overall_score']}/100")
    print("\n5D评分详情:")
    for key, info in report2['interpretations'].items():
        print(f"  {info['chinese_name']}: {info['score']:.1f} ({info['level']}) - {info['description']}")
    
    print("\n" + "=" * 80)
    print("✓ 测试完成")
    print("=" * 80)