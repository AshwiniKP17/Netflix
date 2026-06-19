from django.shortcuts import render, redirect
from .models import Register

def home(request):
    return render(request, "home.html")

def profile(request):
    return render(request, "profile.html")

def aboutus(request):
    return render(request, "aboutus.html")

def contactus(request):
    return render(request, "contactus.html")

def register(request):
    if request.method == "POST":
        name = request.POST['name']
        phone = request.POST['phone']
        email = request.POST['email']
        password = request.POST['password']
        
        Register.objects.create(name=name, phone=phone, email=email, password=password)
        return redirect('/')
    else:
        return render(request, "register.html")

def login(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']
        user = Register.objects.filter(email=email, password=password)
        
        if user:
            return redirect('/home/')
        else:
            return render(request, "login.html")
    else:
        return render(request, "login.html")