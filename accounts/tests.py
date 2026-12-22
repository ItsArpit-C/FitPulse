from django.contrib.auth.models import User
from django.test import TestCase


class AuthFlowTests(TestCase):
    def test_register_creates_user_logs_in_and_goes_to_profile_setup(self):
        response = self.client.post('/register/', {
            'username': 'newuser',
            'password1': 'S0me-long-pass!',
            'password2': 'S0me-long-pass!',
        })
        self.assertRedirects(response, '/profile/setup/', fetch_redirect_response=False)
        self.assertTrue(User.objects.filter(username='newuser').exists())

    def test_dashboard_requires_login(self):
        response = self.client.get('/dashboard/')
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response['Location'])
