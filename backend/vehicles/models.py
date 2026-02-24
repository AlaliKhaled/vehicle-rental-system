from django.db import models
from django.core.exceptions import ValidationError
from decimal import Decimal


# ===============================
# حالات المركبة
# ===============================

class VehicleStatus(models.TextChoices):

    AVAILABLE = "AVAILABLE", "Available"
    RENTED = "RENTED", "Rented"
    MAINTENANCE = "MAINTENANCE", "Maintenance"
    INACTIVE = "INACTIVE", "Inactive"


# ===============================
# أنواع المركبات
# ===============================

class VehicleType(models.TextChoices):

    CAR = "CAR", "Car"
    BIKE = "BIKE", "Bike"
    TRUCK = "TRUCK", "Truck"
    BUS = "BUS", "Bus"


# ===============================
# موديل المركبة
# ===============================

class Vehicle(models.Model):

    vin = models.CharField(
        max_length=17,
        unique=True,
    )

    plate_number = models.CharField(
        max_length=20,
        unique=True,
    )

    make = models.CharField(
        max_length=100,
    )

    model = models.CharField(
        max_length=100,
    )

    year = models.PositiveIntegerField()

    vehicle_type = models.CharField(
        max_length=20,
        choices=VehicleType.choices,
    )

    daily_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    mileage = models.PositiveIntegerField(
        default=0,
        help_text="Current mileage in KM"
    )

    status = models.CharField(
        max_length=20,
        choices=VehicleStatus.choices,
        default=VehicleStatus.AVAILABLE,
    )

    is_active = models.BooleanField(
        default=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:

        ordering = ["-created_at"]

        indexes = [
            models.Index(fields=["status"]),
            models.Index(fields=["is_active"]),
            models.Index(fields=["plate_number"]),
        ]

    def __str__(self):

        return f"{self.make} {self.model} - {self.plate_number}"

    # ===============================
    # Business Logic
    # ===============================

    def can_be_booked(self):
        """
        Vehicle can be booked only if:
        - Status is AVAILABLE
        - Vehicle is active
        """
        return (
            self.status == VehicleStatus.AVAILABLE
            and self.is_active
        )

    def mark_as_rented(self):
        self.status = VehicleStatus.RENTED
        self.save(update_fields=["status"])

    def mark_as_available(self):
        self.status = VehicleStatus.AVAILABLE
        self.save(update_fields=["status"])

    # ===============================
    # Validation
    # ===============================

    def clean(self):

        if self.daily_price <= Decimal("0"):
            raise ValidationError(
                "Daily price must be greater than zero"
            )

        if self.year < 1900 or self.year > 2100:
            raise ValidationError(
                "Invalid manufacturing year"
            )

    # ===============================
    # Save
    # ===============================

    def save(self, *args, **kwargs):

        self.full_clean()

        super().save(*args, **kwargs)