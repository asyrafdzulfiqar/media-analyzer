from django.shortcuts import render, redirect
from .forms import LoginForm, SignupForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login

# Create your views here.

def login_page(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect("/")
        
        else:
            context = {
                "login_form": LoginForm(request.POST),
                "error_message": "User not found!"
            }
            return render(request, "login/index.html", context=context)
    else:
        context = {"login_form": LoginForm()}
        return render(request, "login/index.html", context=context)
    

def signup_page(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        confirm_password = request.POST["confirm_password"]
        email = request.POST["email"]
        
        errors = {}
        
        if password != confirm_password:
            errors["password"] = "Passwords do not match!"
        
        if User.objects.filter(username__exact=username).exists():
            errors["username"] = "Username already exists!"
            
        if errors:
            return render(request, "login/signup.html", context={"signup_form": SignupForm(request.POST), "errors": errors})
        
        user = User.objects.create_user(username=username, password=password, email=email)
        
        if user is not None:
            return redirect("/login/")
        
    else:
        context = {
            "signup_form": SignupForm()
        }
        return render(request, "login/signup.html", context=context)