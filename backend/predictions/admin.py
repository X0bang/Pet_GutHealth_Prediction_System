from django.contrib import admin
from .models import Prediction

@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'pet', 'classification_chinese', 'overall_score', 'created_at']
    list_filter = ['classification_type', 'created_at']
    search_fields = ['user__username', 'pet__name']
    readonly_fields = ['created_at']
