from rest_framework import serializers
from .models import Prediction
from pets.serializers import PetSerializer

class PredictionInputSerializer(serializers.Serializer):
    """预测输入序列化器"""
    pet_id = serializers.IntegerField(required=False, allow_null=True)
    ph_value = serializers.FloatField(min_value=3.0, max_value=10.0)
    inflammation_level = serializers.FloatField(min_value=0.0, max_value=15.0)
    occult_blood = serializers.IntegerField(min_value=0, max_value=1)
    age = serializers.IntegerField(min_value=1, max_value=20)
    bristol_score = serializers.IntegerField(min_value=1, max_value=7)

class PredictionSerializer(serializers.ModelSerializer):
    """预测结果序列化器"""
    pet = PetSerializer(read_only=True)
    user_username = serializers.CharField(source='user.username', read_only=True)
    radar_chart_url = serializers.SerializerMethodField()
    
    classification = serializers.SerializerMethodField()
    scores_5d = serializers.SerializerMethodField()
    input_parameters = serializers.SerializerMethodField()
    
    class Meta:
        model = Prediction
        fields = [
            'id', 'user', 'user_username', 'pet',
            'input_parameters', 'classification', 'scores_5d',
            'overall_score', 'recommendations', 
            'radar_chart_url', 'created_at'
        ]
    
    def get_radar_chart_url(self, obj):
        if obj.radar_chart:
            return obj.radar_chart.url
        return None
    
    def get_classification(self, obj):
        return {
            'type': obj.classification_type,
            'type_chinese': obj.classification_chinese,
            'confidence': obj.confidence
        }
    
    def get_scores_5d(self, obj):
        return {
            'digestive_power': obj.digestive_power,
            'immunity': obj.immunity,
            'mucosal_integrity': obj.mucosal_integrity,
            'bowel_regularity': obj.bowel_regularity,
            'microbiota_diversity': obj.microbiota_diversity
        }
    
    def get_input_parameters(self, obj):
        return {
            'ph_value': obj.ph_value,
            'inflammation_level': obj.inflammation_level,
            'occult_blood': obj.occult_blood,
            'age': obj.age,
            'bristol_score': obj.bristol_score
        }
