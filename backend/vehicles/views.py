from rest_framework import generics, permissions
from .models import Vehicle
from .serializers import VehicleSerializer


class VehicleListAPIView(generics.ListAPIView):

    queryset = Vehicle.objects.filter(is_active=True)
    serializer_class = VehicleSerializer
    permission_classes = [permissions.AllowAny]
