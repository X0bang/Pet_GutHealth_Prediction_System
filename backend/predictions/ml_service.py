"""
ML Service
机器学习模型服务层
"""

import os
import sys
from datetime import datetime
from django.conf import settings
from django.core.files.base import ContentFile
from .models import Prediction

# 添加模型路径
SRC_DIR = os.path.join(settings.BASE_DIR.parent, 'src')
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

# 导入预测函数
predict_complete = None
try:
    from complete_predictor import predict_complete
    print(f"✓ complete_predictor 导入成功")
except ImportError as e:
    print(f"❌ 无法导入 complete_predictor: {e}")
except Exception as e:
    print(f"❌ 导入时发生错误: {e}")


class MLService:
    """
    机器学习服务类
    封装模型预测逻辑
    """
    
    _instance = None
    
    def __new__(cls):
        """单例模式"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def predict(self, pet_id, user, ph_value, inflammation_level, occult_blood, age, bristol_score):
        """
        执行预测
        """
        
        if predict_complete is None:
            raise Exception("模型未加载，请检查 complete_predictor.py")
        
        # 调用模型预测
        result = predict_complete(
            ph_value=float(ph_value),
            inflammation_level=float(inflammation_level),
            occult_blood=int(occult_blood),
            age=int(age),
            bristol_score=int(bristol_score)
        )
        
        # 提取结果
        classification_result = result.get('classification', {})
        scores_5d = result.get('scores_5d', {})
        overall_score = result.get('overall_score', 0)
        recommendations = result.get('recommendations', [])
        
        # 处理雷达图
        radar_chart_file = None
        radar_chart_path = result.get('radar_chart_path')
        
        if radar_chart_path and os.path.exists(radar_chart_path):
            # 读取雷达图文件
            with open(radar_chart_path, 'rb') as f:
                radar_data = f.read()
            
            # 生成新文件名
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'radar_{timestamp}.png'
            radar_chart_file = ContentFile(radar_data, name=filename)
            
            # 删除临时文件
            try:
                os.remove(radar_chart_path)
            except:
                pass
        
        # 获取宠物对象（如果提供了 pet_id）
        pet = None
        if pet_id:
            from pets.models import Pet
            try:
                pet = Pet.objects.get(id=pet_id, user=user)
            except Pet.DoesNotExist:
                pass
        
        # 保存预测结果到数据库
        # 注意：字段名是 classification_type，不是 classification！
        prediction = Prediction.objects.create(
            user=user,
            pet=pet,
            # 分类结果（注意字段名）
            classification_type=classification_result.get('type', ''),
            classification_chinese=classification_result.get('type_chinese', ''),
            confidence=classification_result.get('confidence', 0),
            # 5D 评分
            digestive_power=scores_5d.get('digestive_power', 0),
            immunity=scores_5d.get('immunity', 0),
            mucosal_integrity=scores_5d.get('mucosal_integrity', 0),
            bowel_regularity=scores_5d.get('bowel_regularity', 0),
            microbiota_diversity=scores_5d.get('microbiota_diversity', 0),
            overall_score=overall_score,
            # 建议
            recommendations=recommendations,
            # 输入参数
            ph_value=ph_value,
            inflammation_level=inflammation_level,
            occult_blood=occult_blood,
            age=age,
            bristol_score=bristol_score,
        )
        
        # 保存雷达图
        if radar_chart_file:
            prediction.radar_chart.save(filename, radar_chart_file, save=True)
        
        return {
            'prediction': prediction,
            'raw_result': result
        }
