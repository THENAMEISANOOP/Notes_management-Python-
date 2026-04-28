from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Note
from .forms import NoteForm


@login_required
def dashboard_notes(request):
    print("NOTES DASHBOARD HIT")  # 👈 DEBUG

    query = request.GET.get('q')

    notes = Note.objects.filter(user=request.user).order_by('-created_at')

    if query:
        notes = notes.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query)
        )

    paginator = Paginator(notes, 5)
    page = request.GET.get('page')
    notes_page = paginator.get_page(page)

    return render(request, 'dashboard.html', {
        'notes': notes_page
    })


@login_required
def note_create(request):
    print(request.user)   # 👈 ADD THIS

    form = NoteForm(request.POST or None)

    if form.is_valid():
        note = form.save(commit=False)
        note.user = request.user
        note.save()
        return redirect('dashboard')

    return render(request, 'notes/note_form.html', {'form': form})


@login_required
def note_update(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)

    form = NoteForm(request.POST or None, instance=note)

    if form.is_valid():
        form.save()
        return redirect('dashboard')

    return render(request, 'notes/note_form.html', {'form': form})


@login_required
def note_delete(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)

    if request.method == 'POST':
        note.delete()
        return redirect('dashboard')

    return render(request, 'notes/note_confirm_delete.html', {'note': note})