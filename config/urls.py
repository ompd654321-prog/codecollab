from django.contrib import admin
from django.urls import path
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def login_page(request):
    return render(request, 'login.html')

def register_page(request):
    return render(request, 'register.html')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('login/', login_page),
    path('register/',register_page),
]