from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, redirect
from .models import CustomUser,CustomUserManager
from .forms import UserAdminCreationForm
# Create your views here.


def signup_view(request):
    if request.method == "POST":
        form = UserAdminCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
        return redirect("home")
    else:
        form = UserAdminCreationForm
    return render(request, "accounts/signup.html", {"form": form})


def signin_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            login(request)
        return redirect("home")
    else:
        form = AuthenticationForm
    return render(request, "accounts/signin.html", {"form": form})


def logout_view(request):
    if request.method == "POST":
        logout(request)
        return redirect("login")
    return redirect("home")


@login_required
def profile_view(request):
    user = request.user
    data = CustomUser.objects.request.user
    context = {
        "data": data
    }
    return render(request, "accounts/profile.html", context)

def home_view(request):
    return render(request, "home/home.html")





