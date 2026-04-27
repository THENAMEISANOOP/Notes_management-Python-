"""
notes/models.py — Defines the Note database model.

A "model" in Django is a Python class that represents
a table in the database. Each attribute = one column.

Our Note model stores:
  - which user owns the note (user)
  - the note's title
  - the note's body/content
  - when it was created (auto-filled by Django)
"""

from django.db import models
from django.contrib.auth.models import User   # The built-in User model


class Note(models.Model):
    """
    Represents a single note created by a user.

    Database table: notes_note
    """

    # Which user this note belongs to.
    # ForeignKey means: many notes can belong to one user.
    # on_delete=CASCADE means: if the user is deleted, their notes are deleted too.
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    # The short title of the note (max 200 characters)
    title = models.CharField(max_length=200)

    # The full text/body of the note (no character limit)
    body = models.TextField()

    # The date and time when the note was created.
    # auto_now_add=True means Django fills this in automatically.
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """
        What to show when a Note object is printed.
        Example: "My Shopping List"
        """
        return self.title
