"""
notes/admin.py — Registers our models with the Django Admin panel.

By registering the Note model here, it will appear
in the admin panel at http://127.0.0.1:8000/admin/
so you can view, add, edit, and delete notes directly.
"""

from django.contrib import admin
from .models import Note


# Register the Note model so it shows in the admin panel
admin.site.register(Note)
