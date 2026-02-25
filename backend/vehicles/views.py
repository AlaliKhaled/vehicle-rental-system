from rest_framework import viewsets, permissions
from .models import Vehicle
from .serializers import VehicleSerializer

class VehicleViewSet(viewsets.ModelViewSet):
    """
    بيئة عرض المركبات:
    تم ضبط الصلاحيات إلى AllowAny للسماح للواجهة الخارجية (Vercel)
    بجلب البيانات واختبار الربط بنجاح.
    """
    queryset = Vehicle.objects.all()
    serializer_class = VehicleSerializer
    
    # السطر الأهم: السماح للجميع بالوصول (يحل مشكلة 401 Unauthorized و CORS)
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        # يمكنك إضافة فلترة هنا مستقبلاً إذا أردت
        return Vehicle.objects.all()