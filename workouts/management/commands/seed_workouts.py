from django.core.management.base import BaseCommand

from workouts.models import Exercise


class Command(BaseCommand):

    help = "Populate FitPulse exercise database"

    EXERCISES = [

        {
            "name": "Bench Press",
            "muscle_group": "chest",
            "equipment": "Barbell",
            "description": "Compound chest pressing exercise.",
        },

        {
            "name": "Incline Dumbbell Press",
            "muscle_group": "chest",
            "equipment": "Dumbbells",
            "description": "Targets the upper chest.",
        },

        {
            "name": "Lat Pulldown",
            "muscle_group": "back",
            "equipment": "Cable Machine",
            "description": "Vertical pulling exercise.",
        },

        {
            "name": "Seated Cable Row",
            "muscle_group": "back",
            "equipment": "Cable Machine",
            "description": "Horizontal pulling exercise.",
        },

        {
            "name": "Shoulder Press",
            "muscle_group": "shoulders",
            "equipment": "Dumbbells",
            "description": "Compound shoulder pressing exercise.",
        },

        {
            "name": "Lateral Raises",
            "muscle_group": "shoulders",
            "equipment": "Dumbbells",
            "description": "Targets the lateral deltoids.",
        },

        {
            "name": "Bicep Curls",
            "muscle_group": "arms",
            "equipment": "Dumbbells",
            "description": "Isolation exercise for biceps.",
        },

        {
            "name": "Tricep Pushdowns",
            "muscle_group": "arms",
            "equipment": "Cable Machine",
            "description": "Isolation exercise for triceps.",
        },

        {
            "name": "Squats",
            "muscle_group": "legs",
            "equipment": "Barbell",
            "description": "Compound lower-body exercise.",
        },

        {
            "name": "Leg Press",
            "muscle_group": "legs",
            "equipment": "Leg Press Machine",
            "description": "Lower-body compound exercise.",
        },

        {
            "name": "Romanian Deadlift",
            "muscle_group": "legs",
            "equipment": "Barbell",
            "description": "Targets hamstrings and glutes.",
        },

        {
            "name": "Leg Curls",
            "muscle_group": "legs",
            "equipment": "Machine",
            "description": "Hamstring isolation exercise.",
        },

        {
            "name": "Calf Raises",
            "muscle_group": "legs",
            "equipment": "Machine",
            "description": "Targets the calf muscles.",
        },

        {
            "name": "Plank",
            "muscle_group": "abs",
            "equipment": "Bodyweight",
            "description": "Core stability exercise.",
        },

        {
            "name": "Crunches",
            "muscle_group": "abs",
            "equipment": "Bodyweight",
            "description": "Core flexion exercise.",
        },

        {
            "name": "Walking",
            "muscle_group": "cardio",
            "equipment": "None",
            "description": "Low-impact cardiovascular activity.",
        },

    ]

    def handle(self, *args, **kwargs):

        created_count = 0

        for item in self.EXERCISES:

            exercise, created = Exercise.objects.update_or_create(
                name=item["name"],
                defaults={
                    "muscle_group": item["muscle_group"],
                    "equipment": item["equipment"],
                    "description": item["description"],
                    "is_active": True,
                }
            )

            if created:
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Exercises loaded successfully. "
                f"New exercises: {created_count}"
            )
        )