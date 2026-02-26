from django.urls import path, include
from rest_framework.routers import DefaultRouter
from vehicles.views import VehicleViewSet

# إعداد الـ Router للتعامل مع ViewSet تلقائياً
router = DefaultRouter()
router.register(r'', VehicleViewSet, basename='vehicle')

# Vehicles API URLs
urlpatterns = [
    # الـ Router سيقوم بإنشاء مسارات GET و POST و PUT و DELETE تلقائياً
    path('', include(router.urls)),
]