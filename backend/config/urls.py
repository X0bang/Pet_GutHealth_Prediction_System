"""
Django 主路由配置
Pet Health Assessment Backend
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework import routers

# API 路由
urlpatterns = [
    # Django Admin
    path('admin/', admin.site.urls),
    
    # API 路由
    path('api/auth/', include('users.urls')),
    path('api/pets/', include('pets.urls')),
    path('api/predictions/', include('predictions.urls')),
]

# 开发环境下提供媒体文件访问
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# 自定义 Admin 站点标题
admin.site.site_header = "宠物肠道健康评估系统"
admin.site.site_title = "管理后台"
admin.site.index_title = "欢迎使用管理后台"
