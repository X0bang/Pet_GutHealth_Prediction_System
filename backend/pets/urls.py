from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'', views.PetViewSet, basename='pet')

app_name = 'pets'
urlpatterns = router.urls
