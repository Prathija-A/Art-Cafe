from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def menu(request):
    return render(request, 'menu.html')

def booking(request):
    return render(request, 'booking.html')

def art_booking(request):
    return render(request, 'art_booking.html')

def cafe_booking(request):
    return render(request, 'cafe_booking.html')

def activities(request):
    return render(request, 'activities.html')

def contact(request):
    return render(request, 'contact.html')