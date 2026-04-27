from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm


# HOME ROUTE
def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return redirect('login')


# SIGNUP
def signup(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # auto login
            return redirect('dashboard')
    else:
        form = RegisterForm()

    return render(request, 'signup.html', {'form': form})


# LOGIN PAGE (we use Django built-in view, not custom)


# DASHBOARD (PROTECTED)
@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


# LOGOUT (manual view for clarity)
def user_logout(request):
    logout(request)
    return redirect('login')