from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.utils import timezone
from vehicles.models import Vehicle, VehicleStatus
from .models import Booking
from django.db.models import Sum, Count


@api_view(['GET'])
def dashboard_stats(request):
    """
    Returns dashboard statistics for the office
    """

    today = timezone.now().date()
    first_day_of_month = today.replace(day=1)

    # إجمالي عدد السيارات
    total_vehicles = Vehicle.objects.filter(is_active=True).count()

    # عدد السيارات المؤجرة حاليا (RENTED)
    rented_vehicles = Vehicle.objects.filter(status=VehicleStatus.RENTED).count()

    # إجمالي الحجوزات
    total_bookings = Booking.objects.count()

    # دخل الشهر الحالي (حساب كل الحجوزات المكتملة من بداية الشهر)
    monthly_income = Booking.objects.filter(
        status="completed",
        start_date__gte=first_day_of_month
    ).aggregate(total=Sum('total_price'))['total'] or 0

    data = {
        "total_vehicles": total_vehicles,
        "rented_vehicles": rented_vehicles,
        "total_bookings": total_bookings,
        "monthly_income": monthly_income
    }

    return Response(data)