"""Automated tests for the sticky notes application."""

# pylint: disable=no-member

from django.test import TestCase
from django.urls import reverse

from .models import Note
from .forms import NoteForm


class NoteModelTest(TestCase):
    """Test the sticky note model and its data."""

    def test_note_creation(self):
        """Test note creation by comparing the created note's title
        and content with the original values to ensure the model
        correctly handles user information.
        """
        note = Note.objects.create(
            title='Test Note',
            content='Test content'
        )

        self.assertEqual(note.title, 'Test Note')
        self.assertEqual(note.content, 'Test content')


class NoteFormTest(TestCase):
    """Test the sticky note form and its input validation."""

    def test_valid_form(self):
        """Test form validation by submitting valid data to ensure
        users can successfully enter note information.
        """
        form = NoteForm(data={
            'title': 'Shopping List',
            'content': 'Buy milk and bread'
        })

        self.assertTrue(form.is_valid())

    def test_empty_form(self):
        """Test required fields by submitting empty values to
        ensure users cannot create blank notes.
        """
        form = NoteForm(data={
            'title': '',
            'content': ''
        })

        self.assertFalse(form.is_valid())

    def test_title_length(self):
        """Test the title character limit by submitting 31
        characters to ensure excessively long titles are rejected.
        """
        form = NoteForm(data={
            'title': 'A' * 31,
            'content': 'Test content'
        })

        self.assertFalse(form.is_valid())

    def test_content_length(self):
        """Test the content character limit by submitting 201
        characters to ensure excessively long content is rejected.
        """
        form = NoteForm(data={
            'title': 'Test Note',
            'content': 'A' * 201
        })

        self.assertFalse(form.is_valid())


class NoteViewTest(TestCase):
    """Test the sticky note views and CRUD functionality."""

    def setUp(self):
        """Create an existing note before each test to provide
        consistent and independent test data.
        """
        self.note = Note.objects.create(
            title='Test Note',
            content='Test content'
        )

    def test_note_list(self):
        """Test the homepage by sending a GET request and checking
        the response to ensure existing notes are displayed.
        """
        response = self.client.get(reverse('note_list'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Note')

    def test_create_note(self):
        """Test note creation by submitting valid data and checking
        the note count to ensure new notes are saved.
        """
        response = self.client.post(
            reverse('note_create'),
            {
                'title': 'New Note',
                'content': 'New content'
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Note.objects.count(), 2)

    def test_invalid_note_creation(self):
        """Test invalid note creation by submitting empty fields
        and checking the note count to prevent invalid records
        from being saved.
        """
        response = self.client.post(
            reverse('note_create'),
            {
                'title': '',
                'content': ''
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Note.objects.count(), 1)

    def test_update_note(self):
        """Test note editing by submitting updated values and
        retrieving the note to ensure changes are saved correctly.
        """
        response = self.client.post(
            reverse('note_update', args=[self.note.pk]),
            {
                'title': 'Updated Note',
                'content': 'Updated content'
            }
        )

        self.note.refresh_from_db()

        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.note.title, 'Updated Note')
        self.assertEqual(self.note.content, 'Updated content')

    def test_delete_confirmation(self):
        """Test deletion confirmation by opening the deletion page
        and checking the note count to prevent accidental deletion.
        """
        response = self.client.get(
            reverse('note_delete', args=[self.note.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Note.objects.count(), 1)

    def test_delete_note(self):
        """Test note deletion by submitting a POST request and
        checking the note count to ensure the note is removed.
        """
        response = self.client.post(
            reverse('note_delete', args=[self.note.pk])
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Note.objects.count(), 0)
