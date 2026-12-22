from django.db import models


class Exercise(models.Model):

    MUSCLE_CHOICES = [
        ('chest', 'Chest'),
        ('back', 'Back'),
        ('shoulders', 'Shoulders'),
        ('arms', 'Arms'),
        ('legs', 'Legs'),
        ('abs', 'Abs'),
        ('full_body', 'Full Body'),
        ('cardio', 'Cardio'),
    ]

    name = models.CharField(
        max_length=150,
        unique=True
    )

    muscle_group = models.CharField(
        max_length=20,
        choices=MUSCLE_CHOICES
    )

    description = models.TextField(
        blank=True
    )

    equipment = models.CharField(
        max_length=150,
        blank=True
    )

    is_active = models.BooleanField(
        default=True
    )

    def __str__(self):
        return self.name


class WorkoutPlan(models.Model):

    GOAL_CHOICES = [
        ('bulk', 'Bulk'),
        ('cut', 'Cut'),
    ]

    name = models.CharField(
        max_length=150
    )

    goal = models.CharField(
        max_length=10,
        choices=GOAL_CHOICES
    )

    description = models.TextField(
        blank=True
    )

    days_per_week = models.PositiveIntegerField(
        default=4
    )

    is_active = models.BooleanField(
        default=True
    )

    def __str__(self):
        return f"{self.name} ({self.get_goal_display()})"


class WorkoutExercise(models.Model):

    workout_plan = models.ForeignKey(
        WorkoutPlan,
        on_delete=models.CASCADE,
        related_name='workout_exercises'
    )

    exercise = models.ForeignKey(
        Exercise,
        on_delete=models.PROTECT
    )

    day_number = models.PositiveIntegerField(
        default=1
    )

    sets = models.PositiveIntegerField(
        default=3
    )

    reps = models.CharField(
        max_length=30,
        help_text="Example: 8-12 or 15"
    )

    rest_seconds = models.PositiveIntegerField(
        default=90
    )

    order = models.PositiveIntegerField(
        default=1
    )

    notes = models.TextField(
        blank=True
    )

    def __str__(self):
        return (
            f"{self.exercise.name} - "
            f"{self.workout_plan.name}"
        )

    class Meta:
        ordering = ['day_number', 'order']