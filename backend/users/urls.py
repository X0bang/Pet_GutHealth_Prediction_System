"""
Users App - URLs
用户认证路由
"""

from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('login/', views.LoginView.as_view(), name='login'),
    path('logout/', views.LogoutView.as_view(), name='logout'),
    path('me/', views.CurrentUserView.as_view(), name='current_user'),
    path('check/', views.CheckAuthView.as_view(), name='check_auth'),
    path('register/', views.register, name='register'),  # 新增
]
