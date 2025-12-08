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
