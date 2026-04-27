"""
accounts/views.py — Handles user authentication.

Views are Python functions that receive a web request
and return a web response (an HTML page).

This file handles:
  - home()      → redirects users to the right page
  - signup()    → lets new users create an account
  - dashboard() → the main page after login
"""

from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm


# ─────────────────────────────────────────────
# HOME VIEW
# The root URL "/" lands here.
# We just redirect the user to the right place.
# ─────────────────────────────────────────────
def home(request):
    # If the user is already logged in, send them to the dashboard
    if request.user.is_authenticated:
        return redirect('dashboard')

    # Otherwise, send them to the login page
    return redirect('login')


# ─────────────────────────────────────────────
# SIGNUP VIEW
# Handles the user registration form.
# ─────────────────────────────────────────────
def signup(request):
    # If already logged in, no need to sign up again
    if request.user.is_authenticated:
        return redirect('dashboard')

    # Step 1: Was this a form submission (POST) or just a page visit (GET)?
    if request.method == 'POST':

        # Step 2: Fill the form with the submitted data
        form = RegisterForm(request.POST)

        # Step 3: Check if all fields are valid
        if form.is_valid():

            # Step 4: Save the new user to the database
            new_user = form.save()

            # Step 5: Automatically log the user in after registration
            login(request, new_user)

            # Step 6: Show a welcome message
            messages.success(request, f'Welcome, {new_user.username}! Your account was created.')

            # Step 7: Send them to the dashboard
            return redirect('dashboard')

    else:
        # It's a GET request — just show an empty form
        form = RegisterForm()

    # Render the signup page with the form
    return render(request, 'signup.html', {'form': form})


# ─────────────────────────────────────────────
# DASHBOARD VIEW
# Only logged-in users can see this page.
# The @login_required decorator handles the check.
# ─────────────────────────────────────────────
@login_required
def dashboard(request):
    # Pass the current user's info to the template
    context = {
        'username': request.user.username,
    }
    return render(request, 'dashboard.html', context)