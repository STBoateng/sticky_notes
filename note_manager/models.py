"""Database model for sticky notes."""

from django.db import models


class Note(models.Model):
    """Represent an individual sticky note."""

    title = models.CharField(max_length=30)
    content = models.TextField(max_length=200)

    def __str__(self):
        """Return the note title."""
        return str(self.title)
