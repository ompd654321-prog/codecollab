from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def dashboard(request):
    return render(request, 'dashboard.html')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('dashboard/', dashboard),
    path('', include('accounts.urls')),
    path('', include('rooms.urls')),
]