"""
notes/views.py — Handles all CRUD operations for notes.

CRUD stands for:
  C — Create  → add a new note
  R — Read    → list / view notes
  U — Update  → edit an existing note
  D — Delete  → remove a note

Each function here handles one of these actions.

The @login_required decorator on every view means:
  "Only let logged-in users access this page."
  If not logged in → redirect to login page.
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Note
from .forms import NoteForm


# ─────────────────────────────────────────────
# LIST NOTES  (Read)
# Shows all notes belonging to the current user.
# URL: /notes/
# ─────────────────────────────────────────────
@login_required
def list_notes(request):
    # Fetch only the notes that belong to the logged-in user
    # Ordered so the newest note appears first
    user_notes = Note.objects.filter(user=request.user).order_by('-created_at')

    # Pass the notes to the template so it can display them
    context = {
        'notes': user_notes,
    }
    return render(request, 'notes/list.html', context)


# ─────────────────────────────────────────────
# CREATE NOTE  (Create)
# Shows a blank form and saves the new note.
# URL: /notes/create/
# ─────────────────────────────────────────────
@login_required
def create_note(request):

    # Step 1: Was this a form submission (POST) or just a page visit (GET)?
    if request.method == 'POST':

        # Step 2: Fill the form with the data the user submitted
        form = NoteForm(request.POST)

        # Step 3: Check all fields are valid
        if form.is_valid():

            # Step 4: Save the form data, but DO NOT save to DB yet
            # We need to attach the current user first
            note = form.save(commit=False)

            # Step 5: Set the note's owner to the current user
            note.user = request.user

            # Step 6: Now save to the database
            note.save()

            # Step 7: Show a success message
            messages.success(request, 'Note created successfully!')

            # Step 8: Redirect to the notes list
            return redirect('list_notes')

    else:
        # It's a GET request — show an empty form
        form = NoteForm()

    return render(request, 'notes/create.html', {'form': form})


# ─────────────────────────────────────────────
# EDIT NOTE  (Update)
# Shows a pre-filled form with existing data and saves changes.
# URL: /notes/<id>/edit/
# ─────────────────────────────────────────────
@login_required
def edit_note(request, note_id):

    # Step 1: Find the note by its ID.
    # Also check it belongs to the current user (security!).
    # If not found → return 404 page.
    note = get_object_or_404(Note, id=note_id, user=request.user)

    # Step 2: Was this a form submission or a page visit?
    if request.method == 'POST':

        # Step 3: Fill the form with new data AND link it to the existing note
        form = NoteForm(request.POST, instance=note)

        # Step 4: Validate and save
        if form.is_valid():
            form.save()
            messages.success(request, 'Note updated successfully!')
            return redirect('list_notes')

    else:
        # It's a GET request — show a form PRE-FILLED with the note's current data
        form = NoteForm(instance=note)

    context = {
        'form': form,
        'note': note,    # Pass the note so the template can show its title
    }
    return render(request, 'notes/edit.html', context)


# ─────────────────────────────────────────────
# DELETE NOTE  (Delete)
# Shows a confirmation page, then deletes the note.
# URL: /notes/<id>/delete/
# ─────────────────────────────────────────────
@login_required
def delete_note(request, note_id):

    # Step 1: Find the note and make sure it belongs to this user
    note = get_object_or_404(Note, id=note_id, user=request.user)

    # Step 2: Only delete if the user submitted the confirmation form (POST)
    if request.method == 'POST':
        note_title = note.title       # Save the title for the message
        note.delete()                  # Remove from database
        messages.success(request, f'"{note_title}" was deleted.')
        return redirect('list_notes')

    # Step 3: Show the confirmation page (GET request)
    return render(request, 'notes/delete.html', {'note': note})
