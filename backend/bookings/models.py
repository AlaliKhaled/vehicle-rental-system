from django.db import models, transaction
from django.conf import settings
from django.core.exceptions import ValidationError
from vehicles.models import VehicleStatus


# =========================
# Customer Model
# =========================

class Customer(models.Model):

    full_name = models.CharField(max_length=150)
    phone_number = models.CharField(max_length=20)
    national_id = models.CharField(max_length=50, unique=True)
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.phone_number}"


# =========================
# Booking Model
# =========================

class Booking(models.Model):

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("confirmed", "Confirmed"),
        ("cancelled", "Cancelled"),
        ("completed", "Completed"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="bookings",
    )

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="bookings",
    )

    vehicle = models.ForeignKey(
        "vehicles.Vehicle",
        on_delete=models.CASCADE,
        related_name="bookings",
    )

    start_date = models.DateField()
    end_date = models.DateField()

    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        editable=False
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # =========================
    # حساب السعر
    # =========================

    def calculate_total_price(self):
        days = (self.end_date - self.start_date).days
        if days <= 0:
            raise ValidationError("End date must be after start date")
        return days * self.vehicle.daily_price

    # =========================
    # Validation
    # =========================

    def clean(self):

        if self.end_date <= self.start_date:
            raise ValidationError("End date must be after start date")

        # ==================================================
        # منع تعديل الحجز بعد أن يصبح completed
        # ==================================================
        if self.pk:
            original = Booking.objects.get(pk=self.pk)
            if original.status == "completed":
                if original.vehicle != self.vehicle or \
                   original.start_date != self.start_date or \
                   original.end_date != self.end_date:
                    raise ValidationError(
                        "Cannot modify a completed booking"
                    )

        # ==================================================
        # Only validate availability when creating new booking
        # ==================================================
        if not self.pk:
            if not self.vehicle.can_be_booked():
                raise ValidationError("Vehicle is not available")

        # ==================================================
        # منع التداخل مع حجوزات أخرى
        # ==================================================
        conflicting = Booking.objects.filter(
            vehicle=self.vehicle,
            status__in=["pending", "confirmed"],
            start_date__lt=self.end_date,
            end_date__gt=self.start_date,
        )

        if self.pk:
            conflicting = conflicting.exclude(pk=self.pk)

        if conflicting.exists():
            raise ValidationError("Vehicle already booked for these dates")

    # =========================
    # Save
    # =========================

    @transaction.atomic
    def save(self, *args, **kwargs):
        self.full_clean()
        self.total_price = self.calculate_total_price()
        super().save(*args, **kwargs)

        # =========================
        # Vehicle Status Sync
        # =========================
        if self.status == "confirmed":
            self.vehicle.status = VehicleStatus.RENTED
            self.vehicle.save(update_fields=["status"])
        elif self.status in ["completed", "cancelled"]:
            self.vehicle.status = VehicleStatus.AVAILABLE
            self.vehicle.save(update_fields=["status"])

    def __str__(self):
        return f"Booking #{self.id} - {self.vehicle}"

    class Meta:
        ordering = ["-created_at"]