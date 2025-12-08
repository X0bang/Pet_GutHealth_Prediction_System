"""
Predictions App - Serializers
预测记录序列化器
"""

from rest_framework import serializers
from .models import Prediction
from pets.models import Pet


class PredictionSerializer(serializers.ModelSerializer):
    """
    预测记录序列化器（用于返回数据）
    """
    
    pet_name = serializers.CharField(source='pet.name', read_only=True, allow_null=True)
    radar_chart_url = serializers.SerializerMethodField()
    
    # 添加 classification 作为 classification_type 的别名
    classification = serializers.CharField(source='classification_type', read_only=True)
    
    class Meta:
        model = Prediction
        fields = [
            'id',
            'pet',
            'pet_name',
            'classification',           # 前端期待的字段名
            'classification_type',      # 数据库实际字段名
            'classification_chinese',
            'confidence',
            'digestive_power',
            'immunity',
            'mucosal_integrity',
            'bowel_regularity',
            'microbiota_diversity',
            'overall_score',
            'recommendations',
            'radar_chart',
            'radar_chart_url',
            'ph_value',
            'inflammation_level',
            'occult_blood',
            'age',
            'bristol_score',
            'created_at',
        ]
        read_only_fields = ['id', 'created_at']
    
    def get_radar_chart_url(self, obj):
        """获取雷达图的完整 URL"""
        if obj.radar_chart:
            return obj.radar_chart.url
        return None


class PredictionCreateSerializer(serializers.Serializer):
    """
    预测创建序列化器（用于接收输入参数）
    """
    
    pet_id = serializers.IntegerField(required=False, allow_null=True)
    ph_value = serializers.FloatField(required=True, min_value=0, max_value=14)
    inflammation_level = serializers.FloatField(required=True, min_value=0, max_value=20)
    occult_blood = serializers.IntegerField(required=True, min_value=0, max_value=1)
    age = serializers.IntegerField(required=True, min_value=0, max_value=30)
    bristol_score = serializers.IntegerField(required=True, min_value=1, max_value=7)
    
    def validate_pet_id(self, value):
        """验证宠物 ID"""
        if value is not None:
            try:
                Pet.objects.get(id=value)
            except Pet.DoesNotExist:
                raise serializers.ValidationError("宠物不存在")
        return value
