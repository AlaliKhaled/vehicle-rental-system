from django.urls import path
from vehicles.views import VehicleListAPIView


# Vehicles API URLs
urlpatterns = [
    
    # GET /api/vehicles/
    # Returns list of all active vehicles
    path('', VehicleListAPIView.as_view(), name='vehicle-list'),

]
