from django.contrib import admin
from .models import Pet

@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ['name', 'user', 'breed', 'age', 'gender', 'created_at']
    list_filter = ['gender', 'created_at']
    search_fields = ['name', 'breed', 'user__username']
