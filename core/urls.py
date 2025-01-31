from django.urls import path
from core import views
from models import reviews

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('info/', views.info_list.as_view(), name='info'),
    path('portal/', views.portal, name='portal'),
    path('reviews/', views.review_list.as_view(), name='reviews'),
]