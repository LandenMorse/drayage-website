from django.utils import timezone
from rest_framework.response import Response
from rest_framework.decorators import api_view
from models.holidays.models import Holiday
from .serializer import HolidaySerializer

@api_view(['GET'])
def holiday_list(request):
    year = request.GET.get('year')
    month = request.GET.get('month')
    holidays = Holiday.objects.filter(date__month=month, date__year=year, date__gt=timezone.now())
    serializer = HolidaySerializer(holidays, many=True, context={'request': request})

    return Response(serializer.data)