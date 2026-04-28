from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm
from .models import Profile
from .forms import ProfileForm,UserUpdateForm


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


@login_required
def profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        p_form = ProfileForm(request.POST, request.FILES, instance=profile)
        u_form = UserUpdateForm(request.POST, instance=request.user)

        if p_form.is_valid() and u_form.is_valid():
            p_form.save()
            u_form.save()
            return redirect('profile')

    else:
        p_form = ProfileForm(instance=profile)
        u_form = UserUpdateForm(instance=request.user)

    return render(request, 'profile.html', {
        'p_form': p_form,
        'u_form': u_form,
        'profile': profile
    })