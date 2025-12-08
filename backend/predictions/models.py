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
