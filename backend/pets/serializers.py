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
