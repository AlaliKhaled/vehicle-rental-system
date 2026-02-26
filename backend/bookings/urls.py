from django.urls import path
from bookings.views import BookingListCreateAPIView
from .api import dashboard_stats  # <=== استدعاء Dashboard API

urlpatterns = [
    # إنشاء حجز جديد وعرض جميع الحجوزات
    path('', BookingListCreateAPIView.as_view(), name='booking-list-create'),

    # Dashboard statistics
    path('dashboard/', dashboard_stats, name='dashboard-stats'),
]