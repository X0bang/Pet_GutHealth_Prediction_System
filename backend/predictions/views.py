from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Count, Q
from .models import Prediction
from .serializers import PredictionSerializer, PredictionInputSerializer
from pets.models import Pet
from ml_service import predictor_service
import logging

logger = logging.getLogger(__name__)

class PredictionViewSet(viewsets.ReadOnlyModelViewSet):
    """预测管理 ViewSet"""
    
    serializer_class = PredictionSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """只返回当前用户的预测记录"""
        return Prediction.objects.filter(user=self.request.user).select_related('pet')
    
    @action(detail=False, methods=['post'])
    def predict(self, request):
        """
        执行预测
        POST /api/predictions/predict/
        """
        # 验证输入
        input_serializer = PredictionInputSerializer(data=request.data)
        input_serializer.is_valid(raise_exception=True)
        
        try:
            # 获取宠物（如果提供了 pet_id）
            pet = None
            pet_id = input_serializer.validated_data.get('pet_id')
            if pet_id:
                try:
                    pet = Pet.objects.get(id=pet_id, user=request.user)
                except Pet.DoesNotExist:
                    return Response({
                        'success': False,
                        'message': '宠物不存在或不属于当前用户'
                    }, status=status.HTTP_400_BAD_REQUEST)
            
            # 调用模型服务
            logger.info(f"用户 {request.user.username} 开始预测")
            result = predictor_service.predict(input_serializer.validated_data)
            
            # 保存到数据库
            prediction = Prediction.objects.create(
                user=request.user,
                pet=pet,
                ph_value=input_serializer.validated_data['ph_value'],
                inflammation_level=input_serializer.validated_data['inflammation_level'],
                occult_blood=input_serializer.validated_data['occult_blood'],
                age=input_serializer.validated_data['age'],
                bristol_score=input_serializer.validated_data['bristol_score'],
                classification_type=result['classification']['type'],
                classification_chinese=result['classification']['type_chinese'],
                confidence=result['classification']['confidence'],
                digestive_power=result['scores_5d']['digestive_power'],
                immunity=result['scores_5d']['immunity'],
                mucosal_integrity=result['scores_5d']['mucosal_integrity'],
                bowel_regularity=result['scores_5d']['bowel_regularity'],
                microbiota_diversity=result['scores_5d']['microbiota_diversity'],
                overall_score=result['overall_score'],
                recommendations=result['recommendations'],
                radar_chart=f"radar_charts/{result['radar_chart_filename']}"
            )
            
            logger.info(f"预测完成，ID: {prediction.id}")
            
            # 返回结果
            serializer = PredictionSerializer(prediction)
            return Response({
                'success': True,
                'message': '预测成功',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
            
        except Exception as e:
            logger.error(f"预测失败: {str(e)}", exc_info=True)
            return Response({
                'success': False,
                'message': f'预测失败: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """
        获取统计数据
        GET /api/predictions/statistics/
        """
        predictions = self.get_queryset()
        
        # 基本统计
        total_count = predictions.count()
        
        # 分类统计
        classification_stats = predictions.values('classification_chinese').annotate(
            count=Count('id')
        ).order_by('-count')
        
        # 平均评分
        from django.db.models import Avg
        avg_scores = predictions.aggregate(
            avg_digestive=Avg('digestive_power'),
            avg_immunity=Avg('immunity'),
            avg_mucosal=Avg('mucosal_integrity'),
            avg_bowel=Avg('bowel_regularity'),
            avg_microbiota=Avg('microbiota_diversity'),
            avg_overall=Avg('overall_score')
        )
        
        return Response({
            'success': True,
            'data': {
                'total_predictions': total_count,
                'classification_distribution': list(classification_stats),
                'average_scores': {
                    'digestive_power': round(avg_scores['avg_digestive'] or 0, 2),
                    'immunity': round(avg_scores['avg_immunity'] or 0, 2),
                    'mucosal_integrity': round(avg_scores['avg_mucosal'] or 0, 2),
                    'bowel_regularity': round(avg_scores['avg_bowel'] or 0, 2),
                    'microbiota_diversity': round(avg_scores['avg_microbiota'] or 0, 2),
                    'overall': round(avg_scores['avg_overall'] or 0, 2)
                }
            }
        })
