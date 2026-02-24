from rest_framework import serializers
from .models import Vehicle


class VehicleSerializer(serializers.ModelSerializer):
    """
    Serializer for Vehicle model
    Converts Vehicle model instances to JSON and vice versa
    """

    class Meta:
        model = Vehicle

        # include all fields
        fields = '__all__'

        # read-only fields (cannot be modified via API)
        read_only_fields = (
            'id',
            'created_at',
            'updated_at',
        )
