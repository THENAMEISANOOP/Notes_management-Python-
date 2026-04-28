from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.core.paginator import Paginator

# DRF imports
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .models import Note
from .forms import NoteForm
from .serializers import NoteSerializer



@login_required
def dashboard_notes(request):
    query = request.GET.get('q', '').strip()

    notes = Note.objects.filter(user=request.user).order_by('-created_at')

    # Search
    if query:
        notes = notes.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query)
        )

    # Pagination
    paginator = Paginator(notes, 5)
    page = request.GET.get('page')
    notes_page = paginator.get_page(page)

    return render(request, 'dashboard.html', {
        'notes': notes_page
    })



@login_required
def note_create(request):
    if request.method == 'POST':
        form = NoteForm(request.POST)

        if form.is_valid():
            note = form.save(commit=False)
            note.user = request.user
            note.save()
            return redirect('dashboard')

    else:
        form = NoteForm()

    return render(request, 'notes/note_form.html', {'form': form})



@login_required
def note_update(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)

    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)

        if form.is_valid():
            form.save()
            return redirect('dashboard')

    else:
        form = NoteForm(instance=note)

    return render(request, 'notes/note_form.html', {'form': form})



@login_required
def note_delete(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)

    if request.method == 'POST':
        note.delete()
        return redirect('dashboard')

    return render(request, 'notes/note_confirm_delete.html', {'note': note})




@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def api_notes(request):

    # GET → list notes
    if request.method == 'GET':
        notes = Note.objects.filter(user=request.user)
        serializer = NoteSerializer(notes, many=True)
        return Response(serializer.data)

    # POST → create note
    if request.method == 'POST':
        serializer = NoteSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    



@api_view(['PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def api_note_detail(request, pk):

    try:
        note = Note.objects.get(pk=pk, user=request.user)
    except Note.DoesNotExist:
        return Response({'error': 'Note not found'}, status=404)

    # UPDATE
    if request.method == 'PUT':
        serializer = NoteSerializer(note, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    # DELETE
    if request.method == 'DELETE':
        note.delete()
        return Response(status=204)