"""
accounts/urls.py — URL patterns for the accounts app.

Each path() connects a URL address to a view function.

Pattern:
  path('url/', view_function, name='nickname')

The 'name' is used inside templates with {% url 'nickname' %}
so we don't have to hard-code URLs in HTML.
"""

from django.urls import path
from django.contrib.auth import views as auth_views   # Django's built-in login/logout views
from .views import home, signup, dashboard


urlpatterns = [
    # Root URL → home view (redirects based on login status)
    path('', home, name='home'),

    # Signup page → our custom signup view
    path('signup/', signup, name='signup'),

    # Login page → Django's built-in LoginView
    # We just tell it which template to use
    path('login/', auth_views.LoginView.as_view(
        template_name='login.html',
        redirect_authenticated_user=True,   # If already logged in, skip login page
    ), name='login'),

    # Logout → Django's built-in LogoutView
    # After logout, redirect to the login page
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

    # Dashboard → our custom dashboard view
    path('dashboard/', dashboard, name='dashboard'),
]