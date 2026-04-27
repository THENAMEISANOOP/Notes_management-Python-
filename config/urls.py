"""
urls.py — Main URL configuration for the entire project.

This file connects web addresses (URLs) to the right app.
Think of it like a telephone directory:
  - Someone visits /admin/    → goes to Django admin panel
  - Someone visits /          → goes to the accounts app (login, signup, etc.)
  - Someone visits /notes/    → goes to the notes app (CRUD operations)
"""

from django.contrib import admin
from django.urls import path, include   # 'include' lets us link to other apps' URL files


urlpatterns = [
    # The Django admin panel (built-in)
    # Visit: http://127.0.0.1:8000/admin/
    path('admin/', admin.site.urls),

    # All account-related URLs (login, signup, logout, dashboard)
    # These are defined inside accounts/urls.py
    path('', include('accounts.urls')),

    # All notes-related URLs (list, create, edit, delete)
    # These are defined inside notes/urls.py
    path('notes/', include('notes.urls')),
]
