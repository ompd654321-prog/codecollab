from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login

def login_page(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('/dashboard')

    return render(request, 'login.html')

def register_page(request):

    if request.method == "POST":

        print("FORM SUBMITTED")

        fullname = request.POST.get("fullname")
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        print("Full Name:", fullname)
        print("Username:", username)
        print("Email:", email)

        User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=fullname
        )

        print("USER CREATED SUCCESSFULLY")

        return redirect('/login')

    return render(request, 'register.html')