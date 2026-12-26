"""Views for the sticky notes application."""

from django.shortcuts import render, redirect, get_object_or_404
from .models import Note
from .forms import NoteForm


def note_list(request):
    """Display all sticky notes."""
    # pylint: disable-next=no-member
    notes = Note.objects.all()
    return render(request, 'note_manager/note_list.html',
                  {'notes': notes})


def note_create(request):
    """Create a new sticky note."""
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('note_list')
    else:
        form = NoteForm()

    return render(request, 'note_manager/note_form.html',
                  {'form': form})


def note_update(request, pk):
    """Edit an existing sticky note."""
    note = get_object_or_404(Note, pk=pk)

    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect('note_list')
    else:
        form = NoteForm(instance=note)

    return render(request, 'note_manager/note_form.html',
                  {'form': form})


def note_delete(request, pk):
    """Delete an existing sticky note."""
    note = get_object_or_404(Note, pk=pk)

    if request.method == 'POST':
        note.delete()
        return redirect('note_list')

    return render(request, 'note_manager/note_confirm_delete.html',
                  {'note': note})
