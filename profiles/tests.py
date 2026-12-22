from django.contrib.auth.models import User
from django.test import TestCase

from .models import Profile


def make_profile(height, weight):
    user = User.objects.create_user(f'u{height}{weight}', password='pass12345')
    return Profile.objects.create(user=user, age=20, gender='male', height=height, weight=weight, goal='cut')


class BMITests(TestCase):
    def test_bmi_value(self):
        self.assertEqual(make_profile(170, 70).bmi, 24.22)

    def test_bmi_categories(self):
        self.assertEqual(make_profile(180, 50).bmi_category, 'Underweight')
        self.assertEqual(make_profile(170, 70).bmi_category, 'Normal')
        self.assertEqual(make_profile(170, 80).bmi_category, 'Overweight')
        self.assertEqual(make_profile(170, 100).bmi_category, 'Obese')
