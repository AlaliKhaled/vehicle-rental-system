from rest_framework import serializers
from django.core.exceptions import ValidationError as DjangoValidationError
from .models import Booking


class BookingSerializer(serializers.ModelSerializer):

    class Meta:
        model = Booking
        fields = [
            'id',
            'vehicle',
            'start_date',
            'end_date',
            'total_price',
            'status',
            'created_at',
        ]
        read_only_fields = [
            'id',
            'total_price',
            'status',
            'created_at',
        ]

    # =========================
    # VALIDATION
    # =========================
    def validate(self, attrs):

        vehicle = attrs.get("vehicle")
        start_date = attrs.get("start_date")
        end_date = attrs.get("end_date")

        if end_date <= start_date:
            raise serializers.ValidationError(
                {"end_date": "End date must be after start date"}
            )

        # تحقق توفر المركبة
        if not vehicle.can_be_reserved():
            raise serializers.ValidationError(
                {"vehicle": "Vehicle is not available for reservation"}
            )

        # تحقق التضارب
        conflicting = Booking.objects.filter(
            vehicle=vehicle,
            status__in=["pending", "confirmed"],
            start_date__lt=end_date,
            end_date__gt=start_date,
        )

        if conflicting.exists():
            raise serializers.ValidationError(
                {"vehicle": "Vehicle already booked for these dates"}
            )

        return attrs

    # =========================
    # CREATE
    # =========================
    def create(self, validated_data):

        request = self.context.get("request")

        validated_data["user"] = request.user

        try:
            return super().create(validated_data)

        except DjangoValidationError as e:
            raise serializers.ValidationError(e.message_dict)