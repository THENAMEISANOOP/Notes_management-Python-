"""
accounts/forms.py — Defines the user registration form.

In Django, forms are Python classes that:
  - Define what fields to show (username, email, password)
  - Validate the user's input automatically
  - Save data to the database when valid

We extend Django's built-in UserCreationForm so we
don't have to write password hashing logic ourselves.
"""

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


class RegisterForm(UserCreationForm):
    """
    A custom registration form that adds an email field
    to Django's built-in UserCreationForm.

    Fields shown to the user:
      - username   : the user's login name
      - email      : the user's email address (we added this)
      - password1  : the password
      - password2  : repeat password (to confirm they match)
    """

    # Add an email field (it's not in UserCreationForm by default)
    email = forms.EmailField(required=True, help_text='Enter a valid email address.')

    class Meta:
        # Use Django's built-in User model
        model = User

        # Show these fields in the form (in this order)
        fields = ['username', 'email', 'password1', 'password2']