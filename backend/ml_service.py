"""
ML 模型预测服务
封装 complete_predictor.py 的调用逻辑

这是后端与ML模型的接口层
"""

import sys
from pathlib import Path
from datetime import datetime
from django.conf import settings
import logging

logger = logging.getLogger(__name__)


class PredictorService:
    """
    预测服务（单例模式）
    
    负责：
    1. 加载和初始化 ML 模型
    2. 执行预测
    3. 生成雷达图
    4. 返回结构化结果
    """
    
    _instance = None
    _initialized = False
    
    def __new__(cls):
        """单例模式：确保只加载一次模型"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        """初始化模型（只执行一次）"""
        if not PredictorService._initialized:
            self._load_model()
            PredictorService._initialized = True
    
    def _load_model(self):
        """加载 ML 模型"""
        try:
            logger.info("开始加载 ML 模型...")
            
            # 添加项目根目录的 src 到 Python 路径
            project_root = settings.PROJECT_ROOT
            src_path = project_root / 'src'
            
            if str(src_path) not in sys.path:
                sys.path.insert(0, str(src_path))
            
            # 导入预测器
            from complete_predictor import PetHealthPredictor
            
            # 初始化预测器
            model_path = str(settings.ML_MODEL_PATH)
            scaler_path = str(settings.ML_SCALER_PATH)
            
            self.predictor = PetHealthPredictor(
                model_path=model_path,
                scaler_path=scaler_path
            )
            
            logger.info("✓ ML 模型加载成功")
            
        except Exception as e:
            logger.error(f"✗ ML 模型加载失败: {str(e)}")
            raise RuntimeError(f"模型加载失败: {str(e)}")
    
    def predict(self, input_data):
        """
        执行预测
        
        Args:
            input_data (dict): 输入数据，包含：
                - ph_value: float
                - inflammation_level: float
                - occult_blood: int (0 or 1)
                - age: int
                - bristol_score: int (1-7)
        
        Returns:
            dict: 预测结果，包含：
                - classification: dict (type, type_chinese, confidence)
                - scores_5d: dict (5个维度的评分)
                - overall_score: float
                - recommendations: list
                - radar_chart_filename: str (雷达图文件名)
        """
        try:
            logger.info(f"开始预测，输入参数: {input_data}")
            
            # 生成雷达图文件名
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            radar_filename = f"radar_{timestamp}.png"
            radar_save_path = settings.RADAR_CHART_DIR / radar_filename
            

# 调用预测器
            result = self.predictor.predict_complete(
                ph_value=input_data['ph_value'],
                inflammation_level=input_data['inflammation_level'],
                occult_blood=input_data['occult_blood'],
                age=input_data['age'],
                bristol_score=input_data['bristol_score'],
                generate_radar=True,
                save_radar_path=str(radar_save_path)
            )
            
            # 整理返回结果（使用正确的键名）
            formatted_result = {
                'classification': {
                    'type': result['classification']['type'],
                    'type_chinese': result['classification']['type_chinese'],
                    'confidence': result['classification']['confidence']
                },
                'scores_5d': {
                    'digestive_power': result['scores_5d']['digestive_power'],
                    'immunity': result['scores_5d']['immunity'],
                    'mucosal_integrity': result['scores_5d']['mucosal_integrity'],
                    'bowel_regularity': result['scores_5d']['bowel_regularity'],
                    'microbiota_diversity': result['scores_5d']['microbiota_diversity']
                },
                'overall_score': result['overall_score'],
                'recommendations': result['recommendations'],
                'radar_chart_filename': radar_filename
            }
            
            logger.info(f"✓ 预测完成，分类: {formatted_result['classification']['type_chinese']}")
            
            return formatted_result


            
        except Exception as e:
            logger.error(f"✗ 预测失败: {str(e)}")
            raise RuntimeError(f"预测失败: {str(e)}")
    
    def validate_input(self, input_data):
        """
        验证输入数据
        
        Args:
            input_data (dict): 输入数据
        
        Returns:
            tuple: (is_valid, error_message)
        """
        try:
            # pH 值：3.0 - 10.0
            ph = float(input_data['ph_value'])
            if not (3.0 <= ph <= 10.0):
                return False, "pH值必须在3.0-10.0之间"
            
            # 炎症水平：0.0 - 15.0
            inflammation = float(input_data['inflammation_level'])
            if not (0.0 <= inflammation <= 15.0):
                return False, "炎症水平必须在0.0-15.0之间"
            
            # 隐血：0 或 1
            occult = int(input_data['occult_blood'])
            if occult not in [0, 1]:
                return False, "隐血值必须是0或1"
            
            # 年龄：1 - 20
            age = int(input_data['age'])
            if not (1 <= age <= 20):
                return False, "年龄必须在1-20岁之间"
            
            # 布里斯托分型：1 - 7
            bristol = int(input_data['bristol_score'])
            if not (1 <= bristol <= 7):
                return False, "布里斯托分型必须在1-7之间"
            
            return True, None
            
        except (ValueError, TypeError, KeyError) as e:
            return False, f"输入数据格式错误: {str(e)}"


# 全局单例实例
predictor_service = PredictorService()
