#!/bin/bash

# Django 后端完整文件生成脚本
# 一次性创建所有剩余文件

echo "======================================"
echo "Django 后端文件生成脚本"
echo "======================================"

# ============================================================================
# Pets App - 剩余文件
# ============================================================================

echo "创建 Pets App 文件..."

cat > pets/__init__.py << 'EOF'
# Pets app
EOF

cat > pets/apps.py << 'EOF'
from django.apps import AppConfig

class PetsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'pets'
    verbose_name = '宠物管理'
EOF

cat > pets/admin.py << 'EOF'
from django.contrib import admin
from .models import Pet

@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ['name', 'user', 'breed', 'age', 'gender', 'created_at']
    list_filter = ['gender', 'created_at']
    search_fields = ['name', 'breed', 'user__username']
EOF

cat > pets/serializers.py << 'EOF'
from rest_framework import serializers
from .models import Pet

class PetSerializer(serializers.ModelSerializer):
    user_username = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = Pet
        fields = [
            'id', 'user', 'user_username', 'name', 'breed', 
            'age', 'gender', 'weight', 'photo', 'notes',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'user', 'created_at', 'updated_at']
EOF

cat > pets/views.py << 'EOF'
from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Pet
from .serializers import PetSerializer

class PetViewSet(viewsets.ModelViewSet):
    """宠物管理 ViewSet"""
    
    serializer_class = PetSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """只返回当前用户的宠物"""
        return Pet.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        """创建宠物时自动关联当前用户"""
        serializer.save(user=self.request.user)
EOF

cat > pets/urls.py << 'EOF'
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'', views.PetViewSet, basename='pet')

app_name = 'pets'
urlpatterns = router.urls
EOF

echo "✓ Pets App 文件创建完成"

# ============================================================================
# Predictions App - 完整文件
# ============================================================================

echo "创建 Predictions App 文件..."

mkdir -p predictions

cat > predictions/__init__.py << 'EOF'
# Predictions app
EOF

cat > predictions/apps.py << 'EOF'
from django.apps import AppConfig

class PredictionsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'predictions'
    verbose_name = '预测管理'
EOF

cat > predictions/models.py << 'MODEOF'
from django.db import models
from django.contrib.auth import get_user_model
from pets.models import Pet

User = get_user_model()

class Prediction(models.Model):
    """预测记录模型"""
    
    # 关联
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='predictions', verbose_name='用户')
    pet = models.ForeignKey(Pet, on_delete=models.SET_NULL, null=True, blank=True, related_name='predictions', verbose_name='宠物')
    
    # 输入参数
    ph_value = models.FloatField('pH值')
    inflammation_level = models.FloatField('炎症水平')
    occult_blood = models.IntegerField('隐血')
    age = models.IntegerField('年龄')
    bristol_score = models.IntegerField('布里斯托分型')
    
    # 分类结果
    classification_type = models.CharField('分类类型', max_length=50)
    classification_chinese = models.CharField('分类(中文)', max_length=50)
    confidence = models.FloatField('置信度')
    
    # 5D评分
    digestive_power = models.FloatField('消化力')
    immunity = models.FloatField('免疫力')
    mucosal_integrity = models.FloatField('黏膜完整性')
    bowel_regularity = models.FloatField('排便规律性')
    microbiota_diversity = models.FloatField('菌群多样性')
    overall_score = models.FloatField('综合评分')
    
    # 建议和雷达图
    recommendations = models.JSONField('健康建议')
    radar_chart = models.ImageField('雷达图', upload_to='radar_charts/')
    
    # 时间戳
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    
    class Meta:
        db_table = 'predictions'
        verbose_name = '预测记录'
        verbose_name_plural = '预测记录'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['user', '-created_at']),
        ]
    
    def __str__(self):
        return f"{self.user.username} - {self.classification_chinese} ({self.created_at.strftime('%Y-%m-%d %H:%M')})"
MODEOF

cat > predictions/serializers.py << 'SEREOF'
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
SEREOF

cat > predictions/views.py << 'VIEWEOF'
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
VIEWEOF

cat > predictions/urls.py << 'EOF'
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'', views.PredictionViewSet, basename='prediction')

app_name = 'predictions'
urlpatterns = router.urls
EOF

cat > predictions/admin.py << 'EOF'
from django.contrib import admin
from .models import Prediction

@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'pet', 'classification_chinese', 'overall_score', 'created_at']
    list_filter = ['classification_type', 'created_at']
    search_fields = ['user__username', 'pet__name']
    readonly_fields = ['created_at']
EOF

echo "✓ Predictions App 文件创建完成"

# ============================================================================
# manage.py
# ============================================================================

echo "创建 manage.py..."

cat > manage.py << 'MGEOF'
#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
MGEOF

chmod +x manage.py

echo "✓ manage.py 创建完成"

# ============================================================================
# README.md
# ============================================================================

echo "创建 README.md..."

cat > README.md << 'README_EOF'
# 🐾 宠物肠道健康评估系统 - Django 后端

基于 Django + Django REST Framework 构建的 RESTful API 后端服务。

## 📋 功能特性

- ✅ 用户认证（Django Session Auth）
- ✅ 宠物信息管理
- ✅ 肠道健康预测评估
- ✅ 预测历史记录
- ✅ 数据统计分析
- ✅ 雷达图自动生成

## 🛠️ 技术栈

- Python 3.10+
- Django 4.2
- Django REST Framework 3.14
- SQLite（开发）
- scikit-learn（ML模型）

## 🚀 快速开始

### 1. 创建虚拟环境

\`\`\`bash
python3 -m venv venv
source venv/bin/activate
\`\`\`

### 2. 安装依赖

\`\`\`bash
pip install -r requirements.txt
\`\`\`

### 3. 配置 settings.py

确保 \`config/settings.py\` 中的路径正确：

\`\`\`python
PROJECT_ROOT = BASE_DIR.parent  # 应该指向 fubei_cup/
ML_MODEL_PATH = PROJECT_ROOT / 'models' / 'random_forest_v2_tuned.pkl'
ML_SCALER_PATH = PROJECT_ROOT / 'models' / 'scaler_v2.pkl'
\`\`\`

### 4. 数据库迁移

\`\`\`bash
python manage.py makemigrations
python manage.py migrate
\`\`\`

### 5. 创建测试用户

\`\`\`bash
python manage.py shell
\`\`\`

在 Python shell 中：

\`\`\`python
from django.contrib.auth import get_user_model
User = get_user_model()

# 创建测试用户
User.objects.create_user(username='test1', password='test123', email='test1@example.com')
User.objects.create_user(username='test2', password='test123', email='test2@example.com')

# 创建管理员
User.objects.create_superuser(username='admin', password='admin123', email='admin@example.com')

exit()
\`\`\`

### 6. 启动服务器

\`\`\`bash
python manage.py runserver 0.0.0.0:8000
\`\`\`

## 📡 API 接口

### 认证

\`\`\`
POST   /api/auth/login/      登录
POST   /api/auth/logout/     登出
GET    /api/auth/me/         获取当前用户
GET    /api/auth/check/      检查登录状态
\`\`\`

### 宠物管理

\`\`\`
GET    /api/pets/            获取我的宠物列表
POST   /api/pets/            创建宠物
GET    /api/pets/{id}/       获取宠物详情
PUT    /api/pets/{id}/       更新宠物
DELETE /api/pets/{id}/       删除宠物
\`\`\`

### 预测评估

\`\`\`
POST   /api/predictions/predict/        执行预测
GET    /api/predictions/                获取历史记录
GET    /api/predictions/{id}/           获取预测详情
GET    /api/predictions/statistics/     获取统计数据
\`\`\`

## 🧪 测试

\`\`\`bash
# 登录
curl -c cookies.txt -X POST http://localhost:8000/api/auth/login/ \\
  -H "Content-Type: application/json" \\
  -d '{"username":"test1","password":"test123"}'

# 预测
curl -b cookies.txt -X POST http://localhost:8000/api/predictions/predict/ \\
  -H "Content-Type: application/json" \\
  -d '{
    "ph_value": 6.5,
    "inflammation_level": 2.0,
    "occult_blood": 0,
    "age": 5,
    "bristol_score": 4
  }'
\`\`\`

## 📝 项目结构

\`\`\`
backend/
├── config/              # Django 配置
├── users/               # 用户认证 app
├── pets/                # 宠物管理 app
├── predictions/         # 预测评估 app
├── ml_service.py        # ML 模型服务层
├── media/               # 媒体文件（雷达图等）
├── manage.py            # Django 管理脚本
└── requirements.txt     # 依赖列表
\`\`\`

## 📞 问题反馈

如有问题请联系开发团队。
README_EOF

echo "✓ README.md 创建完成"

echo ""
echo "======================================"
echo "✅ 所有文件创建完成！"
echo "======================================"
echo ""
echo "现在你可以："
echo "  1. 安装依赖: pip install -r requirements.txt"
echo "  2. 数据库迁移: python manage.py migrate"
echo "  3. 创建用户: python manage.py shell"
echo "  4. 启动服务: python manage.py runserver"
echo ""

