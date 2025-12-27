from django.test import TestCase
from .models import User  # Assuming you have a User model in models.py

class UserModelTest(TestCase):

    def setUp(self):
        # Create a user instance for testing
        self.user = User.objects.create(
            username='testuser',
            email='testuser@example.com',
            password='password123'
        )

    def test_user_creation(self):
        # Test if the user was created successfully
        self.assertEqual(self.user.username, 'testuser')
        self.assertEqual(self.user.email, 'testuser@example.com')

    def test_user_str(self):
        # Test the string representation of the user
        self.assertEqual(str(self.user), 'testuser')

    def test_user_email(self):
        # Test if the email is valid
        self.assertTrue('@' in self.user.email)

    def tearDown(self):
        # Clean up after tests
        self.user.delete()