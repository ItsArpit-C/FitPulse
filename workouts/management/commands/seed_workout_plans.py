from django.core.management.base import BaseCommand

from workouts.models import WorkoutPlan, WorkoutExercise, Exercise


class Command(BaseCommand):

    help = "Create predefined workout plans"

    PLANS = {

        "bulk": {
            "name": "FitPulse 4-Day Strength Plan",
            "description": (
                "Four-day upper and lower body training split."
            ),
            "days": 4,

            "exercises": [

                # Day 1 - Upper Body
                ("Bench Press", 1, 4, "8-10", 120),
                ("Lat Pulldown", 1, 3, "10-12", 90),
                ("Shoulder Press", 1, 3, "8-10", 90),
                ("Seated Cable Row", 1, 3, "10-12", 90),
                ("Bicep Curls", 1, 3, "10-12", 60),
                ("Tricep Pushdowns", 1, 3, "10-12", 60),

                # Day 2 - Lower Body
                ("Squats", 2, 4, "8-10", 120),
                ("Romanian Deadlift", 2, 3, "8-10", 120),
                ("Leg Press", 2, 3, "10-12", 90),
                ("Leg Curls", 2, 3, "10-12", 60),
                ("Calf Raises", 2, 3, "12-15", 60),

                # Day 3 - Upper Body
                ("Incline Dumbbell Press", 3, 3, "8-12", 90),
                ("Seated Cable Row", 3, 3, "10-12", 90),
                ("Lateral Raises", 3, 3, "12-15", 60),
                ("Lat Pulldown", 3, 3, "10-12", 90),
                ("Bicep Curls", 3, 3, "10-12", 60),
                ("Tricep Pushdowns", 3, 3, "10-12", 60),

                # Day 4 - Lower Body
                ("Leg Press", 4, 4, "8-12", 120),
                ("Romanian Deadlift", 4, 3, "8-10", 120),
                ("Leg Curls", 4, 3, "10-12", 60),
                ("Calf Raises", 4, 3, "12-15", 60),
                ("Plank", 4, 3, "30-60 sec", 60),
            ],
        },

        "cut": {
            "name": "FitPulse 4-Day Fitness Plan",
            "description": (
                "Four-day resistance training plan "
                "with additional walking."
            ),
            "days": 4,

            "exercises": [

                # Day 1 - Upper Body
                ("Bench Press", 1, 3, "8-12", 90),
                ("Lat Pulldown", 1, 3, "10-12", 90),
                ("Shoulder Press", 1, 3, "10-12", 90),
                ("Seated Cable Row", 1, 3, "10-12", 90),
                ("Bicep Curls", 1, 3, "12-15", 60),
                ("Tricep Pushdowns", 1, 3, "12-15", 60),

                # Day 2 - Lower Body
                ("Squats", 2, 3, "8-12", 120),
                ("Romanian Deadlift", 2, 3, "8-12", 120),
                ("Leg Press", 2, 3, "10-12", 90),
                ("Leg Curls", 2, 3, "12-15", 60),
                ("Calf Raises", 2, 3, "12-15", 60),

                # Day 3 - Upper Body
                ("Incline Dumbbell Press", 3, 3, "10-12", 90),
                ("Seated Cable Row", 3, 3, "10-12", 90),
                ("Lateral Raises", 3, 3, "12-15", 60),
                ("Lat Pulldown", 3, 3, "10-12", 90),
                ("Bicep Curls", 3, 3, "12-15", 60),
                ("Tricep Pushdowns", 3, 3, "12-15", 60),

                # Day 4 - Lower Body + Core
                ("Leg Press", 4, 3, "10-12", 90),
                ("Romanian Deadlift", 4, 3, "8-12", 120),
                ("Leg Curls", 4, 3, "12-15", 60),
                ("Calf Raises", 4, 3, "12-15", 60),
                ("Plank", 4, 3, "30-60 sec", 60),
                ("Walking", 4, 1, "20-30 min", 0),
            ],
        },
    }

    def handle(self, *args, **kwargs):

        for goal, plan_data in self.PLANS.items():

            plan, _ = WorkoutPlan.objects.update_or_create(
                goal=goal,
                name=plan_data["name"],
                defaults={
                    "description": plan_data["description"],
                    "days_per_week": plan_data["days"],
                    "is_active": True,
                },
            )

            for order, exercise_data in enumerate(
                plan_data["exercises"],
                start=1
            ):

                (
                    exercise_name,
                    day,
                    sets,
                    reps,
                    rest
                ) = exercise_data

                exercise = Exercise.objects.get(
                    name=exercise_name
                )

                WorkoutExercise.objects.update_or_create(
                    workout_plan=plan,
                    exercise=exercise,
                    day_number=day,
                    defaults={
                        "sets": sets,
                        "reps": reps,
                        "rest_seconds": rest,
                        "order": order,
                    },
                )

        self.stdout.write(
            self.style.SUCCESS(
                "Workout plans created successfully!"
            )
        )