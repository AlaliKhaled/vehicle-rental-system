from rest_framework import viewsets, permissions
from .models import Vehicle
from .serializers import VehicleSerializer

class VehicleViewSet(viewsets.ModelViewSet):
    """
    بيئة عرض المركبات:
    تم ضبط الصلاحيات إلى AllowAny للسماح للواجهة الخارجية (Vercel)
    بجلب البيانات واختبار الربط بنجاح دون الحاجة لتوكن حالياً.
    """
    queryset = Vehicle.objects.all()
    serializer_class = VehicleSerializer
    
    # السماح بالوصول العام لحل مشكلة Connection Failure في الواجهة
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        # جلب كافة المركبات من قاعدة البيانات التي سيتم إنشاؤها عبر vercel_app.py
        return Vehicle.objects.all()