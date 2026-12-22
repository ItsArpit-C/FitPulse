from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):

    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    ]

    GOAL_CHOICES = [
        ('bulk', 'Bulk'),
        ('cut', 'Cut'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    age = models.PositiveIntegerField()

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    height = models.FloatField(
        help_text="Height in centimeters"
    )

    weight = models.FloatField(
        help_text="Weight in kilograms"
    )

    goal = models.CharField(
        max_length=10,
        choices=GOAL_CHOICES,
        default='bulk'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    preferred_foods = models.ManyToManyField(
        'nutrition.Food',
        blank=True,
        related_name='preferred_by'
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.user.username

    @property
    def bmi(self):

        height_in_meters = self.height / 100

        return round(
            self.weight / (height_in_meters ** 2),
            2
        )

    @property
    def bmi_category(self):

        bmi = self.bmi

        if bmi < 18.5:
            return "Underweight"

        elif bmi < 25:
            return "Normal"

        elif bmi < 30:
            return "Overweight"

        else:
            return "Obese"

class WeightLog(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='weight_logs'
    )

    weight = models.DecimalField(
        max_digits=5,
        decimal_places=2
    )

    date = models.DateField(
        auto_now_add=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.weight} kg"