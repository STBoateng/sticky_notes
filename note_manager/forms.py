"""Forms for the sticky notes application."""

from django import forms
from .models import Note


class NoteForm(forms.ModelForm):
    """Form for creating and editing sticky notes."""

    class Meta:
        """Define the model and fields used by the form."""

        model = Note
        fields = ['title', 'content']
