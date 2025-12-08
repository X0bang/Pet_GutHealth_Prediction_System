"""
Pets App - Models
宠物模型定义
"""

from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Pet(models.Model):
    """宠物模型"""
    
    GENDER_CHOICES = [
        ('male', '公'),
        ('female', '母'),
        ('unknown', '未知'),
    ]
    
    # 关联用户
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='pets',
        verbose_name='主人'
    )
    
    # 基本信息
    name = models.CharField('宠物名称', max_length=100)
    breed = models.CharField('品种', max_length=100, blank=True)
    age = models.IntegerField('年龄')
    gender = models.CharField('性别', max_length=10, choices=GENDER_CHOICES, default='unknown')
    weight = models.FloatField('体重(kg)', blank=True, null=True)
    photo = models.ImageField('照片', upload_to='pet_photos/', blank=True, null=True)
    
    # 备注
    notes = models.TextField('备注', blank=True)
    
    # 时间戳
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)
    
    class Meta:
        db_table = 'pets'
        verbose_name = '宠物'
        verbose_name_plural = '宠物'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} ({self.user.username})"
