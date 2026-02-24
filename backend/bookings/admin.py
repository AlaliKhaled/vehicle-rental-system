from django.contrib import admin
from .models import Booking, Customer


# =========================
# Customer Admin
# =========================

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "full_name",
        "phone_number",
        "national_id",
        "created_at",
    )
    search_fields = (
        "full_name",
        "phone_number",
        "national_id",
    )
    ordering = ("-created_at",)


# =========================
# Booking Admin
# =========================

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "vehicle",
        "customer",
        "status",
        "start_date",
        "end_date",
        "total_price",
        "created_at",
    )
    list_filter = (
        "status",
        "start_date",
        "end_date",
        "created_at",
    )
    search_fields = (
        "vehicle__plate_number",
        "vehicle__vin",
        "customer__full_name",
        "customer__national_id",
    )
    ordering = ("-created_at",)