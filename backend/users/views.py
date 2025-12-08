"""
Users App - Views
用户认证 API 视图
"""

from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth import authenticate, login, logout
from .serializers import UserSerializer, LoginSerializer


class LoginView(APIView):
    """
    用户登录
    POST /api/auth/login/
    """
    
    permission_classes = [AllowAny]  # 允许未认证用户访问
    
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        username = serializer.validated_data['username']
        password = serializer.validated_data['password']
        
        # Django 认证
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            # 登录成功，创建 session
            login(request, user)
            
            return Response({
                'success': True,
                'message': '登录成功',
                'data': {
                    'user': UserSerializer(user).data
                }
            })
        else:
            return Response({
                'success': False,
                'message': '用户名或密码错误'
            }, status=status.HTTP_401_UNAUTHORIZED)


class LogoutView(APIView):
    """
    用户登出
    POST /api/auth/logout/
    """
    
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        logout(request)
        return Response({
            'success': True,
            'message': '登出成功'
        })


class CurrentUserView(APIView):
    """
    获取当前登录用户信息
    GET /api/auth/me/
    """
    
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response({
            'success': True,
            'data': serializer.data
        })


class CheckAuthView(APIView):
    """
    检查登录状态
    GET /api/auth/check/
    """
    
    permission_classes = [AllowAny]
    
    def get(self, request):
        if request.user.is_authenticated:
            return Response({
                'authenticated': True,
                'user': UserSerializer(request.user).data
            })
        else:
            return Response({
                'authenticated': False
            })
