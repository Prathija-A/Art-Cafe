from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('menu/', views.menu, name='menu'),
    path('booking/', views.booking, name='booking'),
    path('art-booking/', views.art_booking, name='art_booking'),
    path('cafe-booking/', views.cafe_booking, name='cafe_booking'),
    path('activities/', views.activities, name='activities'),
    path('contact/', views.contact, name='contact'),
]