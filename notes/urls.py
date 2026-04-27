"""
notes/urls.py — URL patterns for the notes app.

All these URLs start with /notes/ (set in config/urls.py).

So:
  /notes/              → list all notes
  /notes/create/       → create a new note
  /notes/5/edit/       → edit note with ID = 5
  /notes/5/delete/     → delete note with ID = 5

The <int:note_id> part captures the number from the URL
and passes it to the view function as note_id.
"""

from django.urls import path
from . import views   # Import all views from this app


urlpatterns = [
    # List all notes → list_notes view
    path('', views.list_notes, name='list_notes'),

    # Create a new note → create_note view
    path('create/', views.create_note, name='create_note'),

    # Edit a note by its ID → edit_note view
    # <int:note_id> captures a number from the URL
    path('<int:note_id>/edit/', views.edit_note, name='edit_note'),

    # Delete a note by its ID → delete_note view
    path('<int:note_id>/delete/', views.delete_note, name='delete_note'),
]
