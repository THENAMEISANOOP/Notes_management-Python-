"""
notes/forms.py — Defines the form for creating and editing notes.

This form is based on our Note model.
Django will automatically generate form fields
from the model's fields — we just list which ones to show.
"""

from django import forms
from .models import Note


class NoteForm(forms.ModelForm):
    """
    A form for creating and editing a Note.

    It shows two fields to the user:
      - title : a short text input
      - body  : a larger text area
    """

    class Meta:
        # Which model this form is based on
        model = Note

        # Which fields to show in the form
        # (we do NOT include 'user' or 'created_at' — those are set automatically)
        fields = ['title', 'body']

        # Custom labels shown above each field
        labels = {
            'title': 'Note Title',
            'body':  'Note Content',
        }

        # Placeholder text shown inside the input boxes
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter a short title...',
            }),
            'body': forms.Textarea(attrs={
                'placeholder': 'Write your note here...',
                'rows': 6,           # Make the text area 6 lines tall
            }),
        }
