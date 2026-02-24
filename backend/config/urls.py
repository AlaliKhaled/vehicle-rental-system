from django.contrib import admin
from django.urls import path, include

# 🔥 استيراد JWT views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


urlpatterns = [

    # Django Admin
    path('admin/', admin.site.urls),

    # Vehicles API
    path('api/vehicles/', include('vehicles.urls')),

    # Bookings API
    path('api/bookings/', include('bookings.urls')),

    # 🔥 JWT Authentication
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

]