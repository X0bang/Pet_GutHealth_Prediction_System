"""
Predictions App - Views
预测评估 API 视图
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Count, Avg

from .models import Prediction
from .serializers import PredictionSerializer, PredictionCreateSerializer
from .ml_service import MLService


class PredictionViewSet(viewsets.ReadOnlyModelViewSet):
    """
    预测记录视图集
    只读操作（列表、详情）
    """
    
    serializer_class = PredictionSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """只返回当前用户的预测记录"""
        return Prediction.objects.filter(user=self.request.user).order_by('-created_at')
    
    @action(detail=False, methods=['post'])
    def predict(self, request):
        """
        执行预测
        POST /api/predictions/predict/
        
        参数：
        - pet_id: 宠物ID（可选）
        - ph_value: pH值
        - inflammation_level: 炎症水平
        - occult_blood: 隐血（0/1）
        - age: 年龄
        - bristol_score: 布里斯托分型
        """
        try:
            # 验证输入数据
            serializer = PredictionCreateSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            
            # 获取预测服务
            ml_service = MLService()
            
            # 执行预测
            result = ml_service.predict(
                pet_id=serializer.validated_data.get('pet_id'),
                user=request.user,
                ph_value=serializer.validated_data['ph_value'],
                inflammation_level=serializer.validated_data['inflammation_level'],
                occult_blood=serializer.validated_data['occult_blood'],
                age=serializer.validated_data['age'],
                bristol_score=serializer.validated_data['bristol_score']
            )
            
            # 返回预测结果
            prediction = result['prediction']
            prediction_serializer = PredictionSerializer(prediction)
            
            return Response({
                'success': True,
                'message': '预测成功',
                'data': prediction_serializer.data
            })
            
        except Exception as e:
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
        queryset = self.get_queryset()
        
        # 基本统计
        total_predictions = queryset.count()
        
        # 分类分布
        classification_distribution = list(
            queryset.values('classification_chinese')
            .annotate(count=Count('id'))
            .order_by('-count')
        )
        
        # 平均分数
        avg_scores = queryset.aggregate(
            avg_overall=Avg('overall_score'),
            avg_digestive=Avg('digestive_power'),
            avg_immunity=Avg('immunity'),
            avg_mucosal=Avg('mucosal_integrity'),
            avg_bowel=Avg('bowel_regularity'),
            avg_microbiota=Avg('microbiota_diversity'),
        )
        
        return Response({
            'success': True,
            'data': {
                'total_predictions': total_predictions,
                'classification_distribution': classification_distribution,
                'average_scores': avg_scores,
            }
        })
    
    @action(detail=False, methods=['get'])
    def by_pet(self, request):
        """
        按宠物查询预测历史
        GET /api/predictions/by_pet/?pet_id=1
        """
        pet_id = request.query_params.get('pet_id')
        
        if not pet_id:
            return Response({
                'success': False,
                'message': '缺少 pet_id 参数'
            }, status=400)
        
        predictions = self.get_queryset().filter(pet_id=pet_id).order_by('-created_at')
        serializer = self.get_serializer(predictions, many=True)
        
        return Response({
            'success': True,
            'data': serializer.data
        })
    
    @action(detail=False, methods=['get'])
    def pet_statistics(self, request):
        """
        获取某个宠物的统计数据
        GET /api/predictions/pet_statistics/?pet_id=1
        """
        pet_id = request.query_params.get('pet_id')
        
        if not pet_id:
            return Response({
                'success': False,
                'message': '缺少 pet_id 参数'
            }, status=400)
        
        predictions = self.get_queryset().filter(pet_id=pet_id)
        
        if not predictions.exists():
            return Response({
                'success': True,
                'data': {
                    'total_predictions': 0,
                    'classification_distribution': [],
                    'average_scores': None,
                    'trend': []
                }
            })
        
        # 统计数据
        stats = {
            'total_predictions': predictions.count(),
            'classification_distribution': list(
                predictions.values('classification_chinese')
                .annotate(count=Count('id'))
                .order_by('-count')
            ),
            'average_scores': {
                'digestive_power': predictions.aggregate(Avg('digestive_power'))['digestive_power__avg'],
                'immunity': predictions.aggregate(Avg('immunity'))['immunity__avg'],
                'mucosal_integrity': predictions.aggregate(Avg('mucosal_integrity'))['mucosal_integrity__avg'],
                'bowel_regularity': predictions.aggregate(Avg('bowel_regularity'))['bowel_regularity__avg'],
                'microbiota_diversity': predictions.aggregate(Avg('microbiota_diversity'))['microbiota_diversity__avg'],
                'overall': predictions.aggregate(Avg('overall_score'))['overall_score__avg'],
            },
            'trend': list(
                predictions.order_by('created_at')
                .values('created_at', 'overall_score', 'classification_chinese')[:10]
            )
        }
        
        return Response({
            'success': True,
            'data': stats
        })
    
    @action(detail=False, methods=['get'])
    def my_pets_summary(self, request):
        """
        获取我所有宠物的健康摘要
        GET /api/predictions/my_pets_summary/
        """
        from pets.models import Pet
        
        pets = Pet.objects.filter(user=request.user)
        summary = []
        
        for pet in pets:
            latest_prediction = self.get_queryset().filter(pet=pet).order_by('-created_at').first()
            prediction_count = self.get_queryset().filter(pet=pet).count()
            
            summary.append({
                'pet': {
                    'id': pet.id,
                    'name': pet.name,
                    'breed': pet.breed,
                    'age': pet.age,
                },
                'prediction_count': prediction_count,
                'latest_prediction': {
                    'classification_chinese': latest_prediction.classification_chinese if latest_prediction else None,
                    'overall_score': latest_prediction.overall_score if latest_prediction else None,
                    'created_at': latest_prediction.created_at if latest_prediction else None,
                } if latest_prediction else None
            })
        
        return Response({
            'success': True,
            'data': summary
        })
