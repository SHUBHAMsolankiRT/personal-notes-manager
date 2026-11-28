from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import AddNotes


class NotesTests(TestCase):
    def setUp(self):
        self.u1 = User.objects.create_user('alice', password='secret123')
        self.u2 = User.objects.create_user('bob', password='secret123')
        self.note = AddNotes.objects.create(user=self.u1, title='Django', category='Study', content='ORM basics')

    # Authentication
    def test_signup_and_login(self):
        r = self.client.post(reverse('sign_up'), {'username': 'new', 'password': 'abcdef', 'con-password': 'abcdef'})
        self.assertRedirects(r, reverse('login_page'))
        r = self.client.post(reverse('login'), {'username': 'new', 'password': 'abcdef'})
        self.assertRedirects(r, reverse('dashboard'))

    def test_wrong_password_and_missing_account(self):
        r = self.client.post(reverse('login'), {'username': 'alice', 'password': 'bad'})
        self.assertContains(r, 'Enter valid password!')
        r = self.client.post(reverse('login'), {'username': 'ghost', 'password': 'x'})
        self.assertContains(r, 'Account does not exist!')

    def test_signup_validation(self):
        r = self.client.post(reverse('sign_up'), {'username': 'alice', 'password': 'abcdef', 'con-password': 'abcdef'})
        self.assertContains(r, 'Username already taken!')
        r = self.client.post(reverse('sign_up'), {'username': 'z', 'password': 'abcdef', 'con-password': 'xyz123'})
        self.assertContains(r, 'Enter same password!')

    def test_dashboard_requires_login(self):
        self.assertEqual(self.client.get(reverse('dashboard')).status_code, 302)

    # CRUD
    def test_crud_flow(self):
        self.client.login(username='alice', password='secret123')
        self.client.post(reverse('addingNotes'), {'title': 'T', 'category': 'Work', 'content': 'c'})
        n = AddNotes.objects.get(title='T')
        self.assertEqual(self.client.get(reverse('view_notes', args=[n.id])).status_code, 200)
        self.client.post(reverse('update_note', args=[n.id, 1]), {'title': 'T2', 'category': 'Study', 'content': 'd'})
        n.refresh_from_db()
        self.assertEqual((n.title, n.category), ('T2', 'Study'))
        self.client.post(reverse('delete_note', args=[n.id]))
        self.assertFalse(AddNotes.objects.filter(id=n.id).exists())

    # Search / filter
    def test_search_and_category(self):
        AddNotes.objects.create(user=self.u1, title='Gym', category='Personal', content='legs')
        self.client.login(username='alice', password='secret123')
        r = self.client.get(reverse('dashboard'), {'search': 'orm'})
        self.assertContains(r, 'Django'); self.assertNotContains(r, 'Gym')
        r = self.client.get(reverse('dashboard'), {'category': 'Personal'})
        self.assertContains(r, 'Gym'); self.assertNotContains(r, 'ORM basics')

    # Privacy: users cannot touch each other's notes
    def test_user_isolation(self):
        self.client.login(username='bob', password='secret123')
        self.assertEqual(self.client.get(reverse('view_notes', args=[self.note.id])).status_code, 404)
        self.assertEqual(self.client.post(reverse('delete_note', args=[self.note.id])).status_code, 404)
        self.assertNotContains(self.client.get(reverse('dashboard')), 'Django')
        self.assertTrue(AddNotes.objects.filter(id=self.note.id).exists())
