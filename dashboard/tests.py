from django.contrib.auth.models import User
from django.test import TestCase

from profiles.models import Profile, WeightLog


class DashboardTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('lifter', password='pass12345')
        self.client.login(username='lifter', password='pass12345')

    def test_user_without_profile_is_sent_to_profile_setup(self):
        response = self.client.get('/dashboard/')
        self.assertRedirects(response, '/profile/setup/', fetch_redirect_response=False)

    def test_logging_weight_creates_entry_and_updates_profile(self):
        Profile.objects.create(user=self.user, age=21, gender='male', height=175, weight=80, goal='cut')
        response = self.client.post('/analytics/', {'weight': '78.5'})
        self.assertRedirects(response, '/analytics/', fetch_redirect_response=False)
        self.assertEqual(WeightLog.objects.filter(user=self.user).count(), 1)
        self.user.profile.refresh_from_db()
        self.assertEqual(self.user.profile.weight, 78.5)
