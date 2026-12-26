"""Admin configuration for sticky notes."""

from django.contrib import admin
from .models import Note

admin.site.register(Note)
