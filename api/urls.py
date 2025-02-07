from django.urls import path
from .views import holiday_list

urlpatterns = [
    path('holidays/', holiday_list, name='holiday-list')
]
